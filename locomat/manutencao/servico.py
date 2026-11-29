from collections.abc import Callable
from contextlib import AbstractContextManager
from datetime import datetime

from locomat.manutencao.modelo import Reparo
from locomat.manutencao.portas import RepositorioReparos
from locomat.materiais import MaterialService

TAMANHO_MAXIMO_DESCRICAO = 200


class ManutencaoInvalida(ValueError):
    pass


class ManutencaoService:
    """Interface oferecida: registrar_dano, concluir_reparo e listar_em_aberto (H07 e H08).

    Só o módulo materiais muda o estado do material (RN03 e RN05); aqui se registra o
    dano e o reparo e se pede a transição.
    """

    def __init__(self, materiais: MaterialService, repositorio: RepositorioReparos,
                 transacao: Callable[[], AbstractContextManager],
                 relogio: Callable[[], datetime]):
        self._materiais = materiais
        self._repo = repositorio
        self._transacao = transacao
        self._relogio = relogio

    def registrar_dano(self, codigo: str, descricao: str | None,
                       registrado_por: str = "sistema") -> Reparo:
        descricao = (descricao or "").strip()
        if not descricao:
            raise ManutencaoInvalida("Descreva o dano.")
        if len(descricao) > TAMANHO_MAXIMO_DESCRICAO:
            raise ManutencaoInvalida(
                f"A descrição do dano aceita até {TAMANHO_MAXIMO_DESCRICAO} caracteres.")
        with self._transacao():
            material = self._materiais.enviar_para_manutencao(codigo, registrado_por)
            return self._repo.adicionar(Reparo(material.codigo, descricao, registrado_por,
                                               self._relogio()))

    def concluir_reparo(self, codigo: str, registrado_por: str = "sistema") -> Reparo:
        with self._transacao():
            material = self._materiais.concluir_reparo(codigo, registrado_por)
            aberto = self._repo.buscar_aberto(material.codigo)
            return self._repo.concluir(aberto.id, self._relogio())

    def listar_em_aberto(self) -> list[Reparo]:
        return self._repo.listar_abertos()
