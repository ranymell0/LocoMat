from collections.abc import Callable
from contextlib import AbstractContextManager
from datetime import date

from locomat.historico import HistoricoService
from locomat.materiais import MaterialService
from locomat.reservas.modelo import Reserva
from locomat.reservas.portas import RepositorioReservas
from locomat.reservas.regras import sobrepoe


class ReservaInvalida(ValueError):
    pass


class ReservaConflitante(ReservaInvalida):
    pass


class ReservaService:
    """Interface oferecida: reservar, cancelar e listar_ativas (H05 e H06).

    Reservas de um mesmo material nunca se sobrepõem (RN04). A checagem e a gravação
    acontecem na mesma transação, para que duas reservas simultâneas não passem juntas (C02).
    """

    def __init__(self, materiais: MaterialService, historico: HistoricoService,
                 repositorio: RepositorioReservas,
                 transacao: Callable[[], AbstractContextManager]):
        self._materiais = materiais
        self._historico = historico
        self._repo = repositorio
        self._transacao = transacao

    def reservar(self, codigo: str, responsavel: str | None, inicio: date, fim: date,
                 registrado_por: str = "sistema") -> Reserva:
        responsavel = (responsavel or "").strip()
        if not responsavel:
            raise ReservaInvalida("Informe o responsável pela reserva.")
        if fim < inicio:
            raise ReservaInvalida("A data final não pode ser anterior à data inicial.")
        with self._transacao():
            material = self._materiais.obter(codigo)
            conflito = self._buscar_conflito(material.codigo, inicio, fim)
            if conflito is not None:
                raise ReservaConflitante(
                    f"{material.codigo} já está reservado por {conflito.responsavel} de "
                    f"{conflito.inicio.strftime('%d/%m/%Y')} a {conflito.fim.strftime('%d/%m/%Y')}.")
            reserva = self._repo.adicionar(
                Reserva(material.codigo, responsavel, inicio, fim, registrado_por))
            self._historico.registrar(material.codigo, "reserva", registrado_por,
                                      material.estado.value, responsavel)
            return reserva

    def cancelar(self, reserva_id: int, registrado_por: str = "sistema") -> Reserva:
        with self._transacao():
            reserva = self._repo.buscar(reserva_id)
            if reserva is None:
                raise ReservaInvalida("Reserva não encontrada.")
            if reserva.cancelada:
                raise ReservaInvalida("A reserva já foi cancelada.")
            cancelada = self._repo.cancelar(reserva_id)
            material = self._materiais.obter(reserva.material_codigo)
            self._historico.registrar(material.codigo, "cancelamento_reserva", registrado_por,
                                      material.estado.value, reserva.responsavel)
            return cancelada

    def listar_ativas(self) -> list[Reserva]:
        return self._repo.listar_ativas()

    def _buscar_conflito(self, codigo: str, inicio: date, fim: date) -> Reserva | None:
        """Primeira reserva ativa do material que divide algum dia com o período pedido."""
        return next((r for r in self._repo.listar_ativas_por_material(codigo)
                     if sobrepoe(inicio, fim, r.inicio, r.fim)), None)
