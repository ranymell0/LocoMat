from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Emprestimo:
    """Um empréstimo. O prazo é gravado na retirada; em aberto enquanto `devolvido_em` for None."""

    material_codigo: str
    responsavel: str
    retirado_em: date
    prazo: date
    registrado_por: str
    devolvido_em: date | None = None
    id: int | None = None
