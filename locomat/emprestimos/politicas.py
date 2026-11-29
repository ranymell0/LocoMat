from datetime import date, timedelta
from typing import Protocol

from locomat.materiais import Material


class PoliticaDePrazo(Protocol):
    """Strategy: como o prazo de devolução e o atraso são calculados (RN01 e RN02)."""

    def prazo_devolucao(self, retirada: date, material: Material) -> date: ...

    def dias_de_atraso(self, prazo: date, hoje: date) -> int: ...


class PrazoPadrao:
    def __init__(self, dias: int = 7):
        if dias < 1:
            raise ValueError("O prazo deve ter pelo menos um dia.")
        self.dias = dias

    def prazo_devolucao(self, retirada: date, material: Material) -> date:
        return retirada + timedelta(days=self.dias)

    def dias_de_atraso(self, prazo: date, hoje: date) -> int:
        if hoje > prazo:
            return (hoje - prazo).days
        return 0
