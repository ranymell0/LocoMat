from typing import Protocol

from locomat.reservas.modelo import Reserva


class RepositorioReservas(Protocol):
    """Repository: o serviço enxerga reservas como uma coleção, sem saber onde ficam gravadas."""

    def adicionar(self, reserva: Reserva) -> Reserva: ...

    def buscar(self, reserva_id: int) -> Reserva | None: ...

    def cancelar(self, reserva_id: int) -> Reserva: ...

    def listar_ativas_por_material(self, material_codigo: str) -> list[Reserva]: ...

    def listar_ativas(self) -> list[Reserva]: ...
