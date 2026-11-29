from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Reparo:
    """Um dano registrado e o seu reparo. Aberto enquanto `concluido_em` for None."""

    material_codigo: str
    descricao: str
    registrado_por: str
    aberto_em: datetime
    concluido_em: datetime | None = None
    id: int | None = None
