from dataclasses import replace
from datetime import date

from locomat.emprestimos import Emprestimo
from locomat.persistencia.banco import Banco


def _para_emprestimo(linha) -> Emprestimo:
    devolvido = linha["devolvido_em"]
    return Emprestimo(material_codigo=linha["material_codigo"], responsavel=linha["responsavel"],
                      retirado_em=date.fromisoformat(linha["retirado_em"]),
                      prazo=date.fromisoformat(linha["prazo"]),
                      registrado_por=linha["registrado_por"],
                      devolvido_em=date.fromisoformat(devolvido) if devolvido else None,
                      id=linha["id"])


class RepositorioEmprestimosSQL:
    def __init__(self, banco: Banco):
        self._banco = banco

    def adicionar(self, emprestimo: Emprestimo) -> Emprestimo:
        cursor = self._banco.executar(
            "INSERT INTO emprestimo (material_codigo, responsavel, retirado_em, prazo,"
            " registrado_por) VALUES (?, ?, ?, ?, ?)",
            (emprestimo.material_codigo, emprestimo.responsavel, emprestimo.retirado_em.isoformat(),
             emprestimo.prazo.isoformat(), emprestimo.registrado_por))
        return replace(emprestimo, id=cursor.lastrowid)

    def buscar_ativo(self, material_codigo: str) -> Emprestimo | None:
        linha = self._banco.executar(
            "SELECT * FROM emprestimo WHERE material_codigo = ? AND devolvido_em IS NULL"
            " ORDER BY id DESC", (material_codigo,)).fetchone()
        return _para_emprestimo(linha) if linha else None

    def registrar_devolucao(self, emprestimo_id: int, devolvido_em: date) -> Emprestimo:
        self._banco.executar("UPDATE emprestimo SET devolvido_em = ? WHERE id = ?",
                             (devolvido_em.isoformat(), emprestimo_id))
        return _para_emprestimo(self._banco.executar("SELECT * FROM emprestimo WHERE id = ?",
                                                     (emprestimo_id,)).fetchone())

    def listar_ativos(self) -> list[Emprestimo]:
        linhas = self._banco.executar(
            "SELECT * FROM emprestimo WHERE devolvido_em IS NULL ORDER BY prazo, id").fetchall()
        return [_para_emprestimo(l) for l in linhas]
