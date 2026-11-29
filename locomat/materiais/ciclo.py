"""Ciclo do material (RN03): disponível, emprestado, reservado, em manutenção.

Padrão State: cada estado é um objeto que sabe quais eventos aceita e para qual estado
leva. Quem usa o ciclo (MaterialService) não conhece a tabela de transições.
"""
from locomat.materiais.modelo import EstadoMaterial as E

_EVENTOS = ("emprestar", "reservar", "devolver", "enviar_para_manutencao", "concluir_reparo")


class TransicaoInvalida(Exception):
    pass


class EstadoDoMaterial:
    """Estado base: recusa todo evento. Cada estado concreto sobrescreve os que aceita."""

    valor: E
    rotulo: str

    def _recusar(self, evento: str):
        raise TransicaoInvalida(
            f"Não é possível {evento.replace('_', ' ')}: o material está {self.rotulo}.")

    def emprestar(self) -> "EstadoDoMaterial":
        return self._recusar("emprestar")

    def reservar(self) -> "EstadoDoMaterial":
        return self._recusar("reservar")

    def devolver(self) -> "EstadoDoMaterial":
        return self._recusar("devolver")

    def enviar_para_manutencao(self) -> "EstadoDoMaterial":
        return self._recusar("enviar_para_manutencao")

    def concluir_reparo(self) -> "EstadoDoMaterial":
        return self._recusar("concluir_reparo")


class _Disponivel(EstadoDoMaterial):
    valor, rotulo = E.DISPONIVEL, "disponível"

    def emprestar(self):
        return _EMPRESTADO

    def reservar(self):
        return _RESERVADO

    def enviar_para_manutencao(self):
        return _EM_MANUTENCAO


class _Reservado(EstadoDoMaterial):
    valor, rotulo = E.RESERVADO, "reservado"

    def emprestar(self):
        return _EMPRESTADO

    def devolver(self):
        return _DISPONIVEL

    def enviar_para_manutencao(self):
        return _EM_MANUTENCAO


class _Emprestado(EstadoDoMaterial):
    valor, rotulo = E.EMPRESTADO, "emprestado"

    def devolver(self):
        return _DISPONIVEL

    def enviar_para_manutencao(self):
        return _EM_MANUTENCAO


class _EmManutencao(EstadoDoMaterial):
    valor, rotulo = E.EM_MANUTENCAO, "em manutenção"

    def concluir_reparo(self):  # RN05
        return _DISPONIVEL


_DISPONIVEL, _RESERVADO = _Disponivel(), _Reservado()
_EMPRESTADO, _EM_MANUTENCAO = _Emprestado(), _EmManutencao()
_ESTADOS = {e.valor: e for e in (_DISPONIVEL, _RESERVADO, _EMPRESTADO, _EM_MANUTENCAO)}


def estado_de(estado: E) -> EstadoDoMaterial:
    return _ESTADOS[estado]


def pode_transitar(origem: E, destino: E) -> bool:
    """Existe algum evento que leva de `origem` a `destino`? Pergunta ao próprio estado."""
    estado = estado_de(origem)
    for evento in _EVENTOS:
        try:
            if getattr(estado, evento)().valor == destino:
                return True
        except TransicaoInvalida:
            continue
    return False
