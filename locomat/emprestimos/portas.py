from datetime import date
from typing import Protocol

from locomat.emprestimos.modelo import Emprestimo


class RepositorioEmprestimos(Protocol):
    def adicionar(self, emprestimo: Emprestimo) -> Emprestimo: ...

    def buscar_ativo(self, material_codigo: str) -> Emprestimo | None: ...

    def registrar_devolucao(self, emprestimo_id: int, devolvido_em: date) -> Emprestimo: ...

    def listar_ativos(self) -> list[Emprestimo]: ...
