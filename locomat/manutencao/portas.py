from datetime import datetime
from typing import Protocol

from locomat.manutencao.modelo import Reparo


class RepositorioReparos(Protocol):
    def adicionar(self, reparo: Reparo) -> Reparo: ...

    def buscar_aberto(self, material_codigo: str) -> Reparo | None: ...

    def concluir(self, reparo_id: int, concluido_em: datetime) -> Reparo: ...

    def listar_abertos(self) -> list[Reparo]: ...
