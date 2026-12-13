from collections.abc import Callable
from contextlib import AbstractContextManager

from locomat.historico import HistoricoService
from locomat.materiais.ciclo import estado_de
from locomat.materiais.modelo import Conservacao, EstadoMaterial, Material, TipoMaterial
from locomat.materiais.portas import RepositorioMateriais


class MaterialInvalido(ValueError):
    pass


class CodigoDuplicado(MaterialInvalido):
    pass


class MaterialNaoEncontrado(MaterialInvalido):
    pass


def _normalizar_codigo(codigo: str) -> str:
    return (codigo or "").strip().upper()


class MaterialService:
    """Interface oferecida: cadastrar, listar, obter (H01 e H02) e os eventos do ciclo do
    material: emprestar, devolver, reservar, liberar_reserva, enviar_para_manutencao e
    concluir_reparo (RN03 e RN05)."""

    def __init__(self, repositorio: RepositorioMateriais, historico: HistoricoService,
                 transacao: Callable[[], AbstractContextManager]):
        self._repo = repositorio
        self._historico = historico
        self._transacao = transacao

    def cadastrar(self, codigo: str, nome: str, tipo: str, conservacao: str,
                  registrado_por: str = "sistema") -> Material:
        codigo, nome = _normalizar_codigo(codigo), (nome or "").strip()
        if not codigo:
            raise MaterialInvalido("Informe o código do material.")
        if not nome:
            raise MaterialInvalido("Informe o nome do material.")
        try:
            tipo_ = TipoMaterial(tipo)
            conservacao_ = Conservacao(conservacao)
        except ValueError as erro:
            raise MaterialInvalido("Tipo ou estado de conservação inválido.") from erro

        # Material e movimento de cadastro são gravados juntos ou não são gravados (C04).
        with self._transacao():
            if self._repo.buscar_por_codigo(codigo) is not None:
                raise CodigoDuplicado(f"Já existe um material com o código {codigo}.")
            material = self._repo.adicionar(Material(codigo, nome, tipo_, conservacao_))
            self._historico.registrar(codigo, "cadastro", registrado_por,
                                      EstadoMaterial.DISPONIVEL.value)
        return material

    def listar(self, tipo: str | None = None, estado: str | None = None) -> list[Material]:
        return self._repo.listar(TipoMaterial(tipo) if tipo else None,
                                 EstadoMaterial(estado) if estado else None)

    def obter(self, codigo: str) -> Material:
        material = self._repo.buscar_por_codigo(_normalizar_codigo(codigo))
        if material is None:
            raise MaterialNaoEncontrado(f"Material {_normalizar_codigo(codigo) or '(vazio)'} não encontrado.")
        return material

    def emprestar(self, codigo: str, registrado_por: str = "sistema",
                  responsavel: str | None = None) -> Material:
        return self._aplicar(codigo, "emprestar", "emprestimo", registrado_por, responsavel)

    def devolver(self, codigo: str, registrado_por: str = "sistema",
                 responsavel: str | None = None) -> Material:
        return self._aplicar(codigo, "devolver", "devolucao", registrado_por, responsavel)

    def reservar(self, codigo: str, registrado_por: str = "sistema",
                 responsavel: str | None = None) -> Material:
        return self._aplicar(codigo, "reservar", "reserva", registrado_por, responsavel)

    def liberar_reserva(self, codigo: str, registrado_por: str = "sistema",
                        responsavel: str | None = None) -> Material:
        # No State, liberar reserva é o evento "devolver" a partir de reservado.
        return self._aplicar(codigo, "devolver", "liberacao_reserva", registrado_por, responsavel)

    def enviar_para_manutencao(self, codigo: str, registrado_por: str = "sistema") -> Material:
        return self._aplicar(codigo, "enviar_para_manutencao", "dano", registrado_por, None)

    def concluir_reparo(self, codigo: str, registrado_por: str = "sistema") -> Material:
        return self._aplicar(codigo, "concluir_reparo", "conclusao_manutencao", registrado_por, None)

    def _aplicar(self, codigo: str, evento: str, tipo_movimento: str, registrado_por: str,
                 responsavel: str | None) -> Material:
        # Mudança de estado e movimento no histórico andam juntos (C04).
        with self._transacao():
            material = self.obter(codigo)
            novo_estado = getattr(estado_de(material.estado), evento)()
            atualizado = self._repo.atualizar_estado(material.codigo, novo_estado.valor)
            self._historico.registrar(material.codigo, tipo_movimento, registrado_por,
                                      novo_estado.valor.value, responsavel)
        return atualizado
