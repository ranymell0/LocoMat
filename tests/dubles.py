"""Dublês de teste (fakes) compartilhados: só substituem o que é lento, externo ou não determinístico."""
from contextlib import contextmanager
from dataclasses import replace
from datetime import datetime, timezone

from locomat.historico import HistoricoService
from locomat.materiais import EstadoMaterial, Material, MaterialService, TipoMaterial


def relogio_fixo(momento: datetime | None = None):
    """Relógio que sempre devolve o mesmo instante (teste repetível)."""
    fixo = momento or datetime(2026, 11, 20, 10, 0, tzinfo=timezone.utc)
    return lambda: fixo


@contextmanager
def transacao_nula():
    yield


class RepositorioMateriaisEmMemoria:
    """Fake da porta RepositorioMateriais."""

    def __init__(self):
        self._itens: dict[str, Material] = {}
        self._sequencia = 0

    def adicionar(self, material: Material) -> Material:
        self._sequencia += 1
        novo = replace(material, id=self._sequencia)
        self._itens[novo.codigo] = novo
        return novo

    def buscar_por_codigo(self, codigo: str) -> Material | None:
        return self._itens.get(codigo)

    def listar(self, tipo: TipoMaterial | None = None,
               estado: EstadoMaterial | None = None) -> list[Material]:
        return sorted((m for m in self._itens.values()
                       if (tipo is None or m.tipo == tipo) and (estado is None or m.estado == estado)),
                      key=lambda m: m.codigo)

    def atualizar_estado(self, codigo: str, estado: EstadoMaterial) -> Material:
        atualizado = replace(self._itens[codigo], estado=estado)
        self._itens[codigo] = atualizado
        return atualizado


class RepositorioHistoricoEmMemoria:
    """Fake da porta RepositorioHistorico."""

    def __init__(self):
        self.movimentos = []

    def adicionar(self, movimento):
        movimento = replace(movimento, id=len(self.movimentos) + 1)
        self.movimentos.append(movimento)
        return movimento

    def listar_por_material(self, material_codigo: str):
        return [m for m in self.movimentos if m.material_codigo == material_codigo]


class RepositorioReparosEmMemoria:
    """Fake da porta RepositorioReparos (módulo manutencao)."""

    def __init__(self):
        self._itens = []

    def adicionar(self, reparo):
        novo = replace(reparo, id=len(self._itens) + 1)
        self._itens.append(novo)
        return novo

    def buscar_aberto(self, material_codigo: str):
        return next((r for r in self._itens
                     if r.material_codigo == material_codigo and r.concluido_em is None), None)

    def concluir(self, reparo_id: int, concluido_em):
        for posicao, reparo in enumerate(self._itens):
            if reparo.id == reparo_id:
                self._itens[posicao] = replace(reparo, concluido_em=concluido_em)
                return self._itens[posicao]
        raise KeyError(reparo_id)

    def listar_abertos(self):
        return [r for r in self._itens if r.concluido_em is None]


class RepositorioEmprestimosEmMemoria:
    """Fake da porta RepositorioEmprestimos (módulo emprestimos)."""

    def __init__(self):
        self._itens = []

    def adicionar(self, emprestimo):
        novo = replace(emprestimo, id=len(self._itens) + 1)
        self._itens.append(novo)
        return novo

    def buscar_ativo(self, material_codigo: str):
        return next((e for e in self._itens
                     if e.material_codigo == material_codigo and e.devolvido_em is None), None)

    def registrar_devolucao(self, emprestimo_id: int, devolvido_em):
        for posicao, emprestimo in enumerate(self._itens):
            if emprestimo.id == emprestimo_id:
                self._itens[posicao] = replace(emprestimo, devolvido_em=devolvido_em)
                return self._itens[posicao]
        raise KeyError(emprestimo_id)

    def listar_ativos(self):
        return [e for e in self._itens if e.devolvido_em is None]


class RepositorioReservasEmMemoria:
    """Fake da porta RepositorioReservas (módulo reservas): mesma regra do SQL, sem banco."""

    def __init__(self):
        self._itens = []

    def adicionar(self, reserva):
        nova = replace(reserva, id=len(self._itens) + 1)
        self._itens.append(nova)
        return nova

    def buscar(self, reserva_id: int):
        return next((r for r in self._itens if r.id == reserva_id), None)

    def cancelar(self, reserva_id: int):
        for posicao, reserva in enumerate(self._itens):
            if reserva.id == reserva_id:
                self._itens[posicao] = replace(reserva, cancelada=True)
                return self._itens[posicao]
        raise KeyError(reserva_id)

    def listar_ativas_por_material(self, material_codigo: str):
        return sorted((r for r in self._itens
                       if r.material_codigo == material_codigo and not r.cancelada),
                      key=lambda r: (r.inicio, r.id))

    def listar_ativas(self):
        return sorted((r for r in self._itens if not r.cancelada),
                      key=lambda r: (r.inicio, r.id))

    def contar_ativas_por_responsavel(self, responsavel: str):
        alvo = responsavel.casefold()
        return sum(1 for r in self._itens
                   if not r.cancelada and r.responsavel.casefold() == alvo)


def montar_materiais_em_memoria(relogio=None):
    """Serviços de domínio ligados só a fakes: teste de unidade, sem banco."""
    historico = HistoricoService(RepositorioHistoricoEmMemoria(), relogio or relogio_fixo())
    servico = MaterialService(RepositorioMateriaisEmMemoria(), historico, transacao_nula)
    return servico, historico
