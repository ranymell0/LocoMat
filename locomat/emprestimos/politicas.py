from datetime import date, timedelta
from typing import Protocol

from locomat.materiais import Material, TipoMaterial

PRAZO_PADRAO_EM_DIAS = 7  # RN01: único lugar onde o valor do prazo padrão aparece


class PoliticaDePrazo(Protocol):
    """Strategy: como o prazo de devolução e o atraso são calculados (RN01 e RN02).

    O prazo recebe o material (e não só a data) para que uma política futura possa
    variar o prazo pelo tipo sem mudar esta interface nem o serviço de empréstimo.
    """

    def prazo_devolucao(self, retirada: date, material: Material) -> date: ...

    def dias_de_atraso(self, prazo: date, hoje: date) -> int: ...


def _atraso_em_dias(prazo: date, hoje: date) -> int:  # RN02
    return max(0, (hoje - prazo).days)


class PrazoPadrao:
    """Mesmo prazo para todo material; atraso em dias corridos depois do prazo."""

    def __init__(self, dias: int = PRAZO_PADRAO_EM_DIAS):
        if dias < 1:
            raise ValueError("O prazo deve ter pelo menos um dia.")
        self.dias = dias

    def prazo_devolucao(self, retirada: date, material: Material) -> date:
        return retirada + timedelta(days=self.dias)

    def dias_de_atraso(self, prazo: date, hoje: date) -> int:
        return _atraso_em_dias(prazo, hoje)


class PrazoPorTipo:
    """Prazo de devolução conforme o tipo do material (mudança M01).

    Tipos sem entrada na tabela usam o prazo padrão. A tabela é injetada na composição.
    """

    def __init__(self, dias_por_tipo: dict[TipoMaterial, int],
                 padrao: int = PRAZO_PADRAO_EM_DIAS):
        if padrao < 1:
            raise ValueError("O prazo padrão deve ter pelo menos um dia.")
        for tipo, dias in dias_por_tipo.items():
            if dias < 1:
                raise ValueError(f"O prazo de {tipo.value} deve ter pelo menos um dia.")
        self._dias_por_tipo = dict(dias_por_tipo)
        self._padrao = padrao

    def prazo_devolucao(self, retirada: date, material: Material) -> date:
        dias = self._dias_por_tipo.get(material.tipo, self._padrao)
        return retirada + timedelta(days=dias)

    def dias_de_atraso(self, prazo: date, hoje: date) -> int:
        return _atraso_em_dias(prazo, hoje)
