from collections.abc import Callable
from contextlib import AbstractContextManager
from datetime import date

from locomat.acesso import CadastroAcesso
from locomat.emprestimos.modelo import Emprestimo
from locomat.emprestimos.politicas import PoliticaDePrazo
from locomat.emprestimos.portas import RepositorioEmprestimos
from locomat.materiais import MaterialService


class EmprestimoInvalido(ValueError):
    pass


class EmprestimoService:
    """Interface oferecida: emprestar, devolver, listar_ativos, listar_atrasados,
    atrasados_por_responsavel e dias_de_atraso (H03, H04 e M02).

    O prazo e o atraso vêm da política injetada (Strategy); o estado do material, do módulo
    materiais; a data de hoje, do relógio injetado (testes não dependem do relógio real).
    """

    def __init__(self, materiais: MaterialService, repositorio: RepositorioEmprestimos,
                 transacao: Callable[[], AbstractContextManager], politica: PoliticaDePrazo,
                 relogio: Callable[[], date], acesso: CadastroAcesso | None = None):
        self._materiais = materiais
        self._repo = repositorio
        self._transacao = transacao
        self._politica = politica
        self._relogio = relogio
        self._acesso = acesso

    def emprestar(self, codigo: str, responsavel: str | None,
                  registrado_por: str = "sistema") -> Emprestimo:
        responsavel = (responsavel or "").strip()
        if not responsavel:
            raise EmprestimoInvalido("Informe o responsável pelo empréstimo.")
        if self._acesso is not None and not self._acesso.autorizado(responsavel):
            raise EmprestimoInvalido(
                f"{responsavel} não está autorizado a retirar ou reservar material.")
        # Estado do material, movimento e empréstimo são gravados juntos ou não são gravados.
        with self._transacao():
            material = self._materiais.emprestar(codigo, registrado_por, responsavel)
            hoje = self._relogio()
            return self._repo.adicionar(Emprestimo(
                material.codigo, responsavel, hoje,
                self._politica.prazo_devolucao(hoje, material), registrado_por))

    def devolver(self, codigo: str, registrado_por: str = "sistema") -> Emprestimo:
        with self._transacao():
            material = self._materiais.obter(codigo)
            aberto = self._repo.buscar_ativo(material.codigo)
            if aberto is None:
                raise EmprestimoInvalido(f"Não há empréstimo em aberto para {material.codigo}.")
            self._materiais.devolver(material.codigo, registrado_por, aberto.responsavel)
            return self._repo.registrar_devolucao(aberto.id, self._relogio())

    def listar_ativos(self) -> list[Emprestimo]:
        return self._repo.listar_ativos()

    def dias_de_atraso(self, emprestimo: Emprestimo) -> int:
        """Empréstimo devolvido conta até a devolução; em aberto, até hoje."""
        return self._politica.dias_de_atraso(emprestimo.prazo,
                                             emprestimo.devolvido_em or self._relogio())

    def listar_atrasados(self) -> list[Emprestimo]:
        return [e for e in self._repo.listar_ativos() if self.dias_de_atraso(e) > 0]

    def atrasados_por_responsavel(self) -> list[tuple[str, list[tuple[Emprestimo, int]]]]:
        """M02: empréstimos em atraso agrupados pelo responsável, com os dias de atraso."""
        grupos: dict[str, list[tuple[Emprestimo, int]]] = {}
        for emprestimo in self.listar_atrasados():
            grupos.setdefault(emprestimo.responsavel, []).append(
                (emprestimo, self.dias_de_atraso(emprestimo)))
        return sorted(grupos.items(), key=lambda item: item[0].casefold())
