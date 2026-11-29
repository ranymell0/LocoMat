from datetime import date, timedelta
from typing import Protocol

from locomat.materiais import Material

PRAZO_PADRAO_EM_DIAS = 7  # RN01: único lugar onde o valor do prazo padrão aparece


class PoliticaDePrazo(Protocol):
    """Strategy: como o prazo de devolução e o atraso são calculados (RN01 e RN02).

    O prazo recebe o material (e não só a data) para que uma política futura possa
    variar o prazo pelo tipo sem mudar esta interface nem o serviço de empréstimo.
    """

    def prazo_devolucao(self, retirada: date, material: Material) -> date: ...

    def dias_de_atraso(self, prazo: date, hoje: date) -> int: ...


class PrazoPadrao:
    """Mesmo prazo para todo material; atraso em dias corridos depois do prazo."""

    def __init__(self, dias: int = PRAZO_PADRAO_EM_DIAS):
        if dias < 1:
            raise ValueError("O prazo deve ter pelo menos um dia.")
        self.dias = dias

    def prazo_devolucao(self, retirada: date, material: Material) -> date:
        return retirada + timedelta(days=self.dias)

    def dias_de_atraso(self, prazo: date, hoje: date) -> int:  # RN02
        return max(0, (hoje - prazo).days)
