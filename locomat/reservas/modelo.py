from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Reserva:
    """Reserva de um material por um período de dias (início e fim inclusivos)."""

    material_codigo: str
    responsavel: str
    inicio: date
    fim: date
    registrado_por: str
    cancelada: bool = False
    id: int | None = None
