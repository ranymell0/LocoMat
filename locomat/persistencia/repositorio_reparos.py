from dataclasses import replace
from datetime import datetime

from locomat.manutencao import Reparo
from locomat.persistencia.banco import Banco


def _para_reparo(linha) -> Reparo:
    concluido = linha["concluido_em"]
    return Reparo(material_codigo=linha["material_codigo"], descricao=linha["descricao"],
                  registrado_por=linha["registrado_por"],
                  aberto_em=datetime.fromisoformat(linha["aberto_em"]),
                  concluido_em=datetime.fromisoformat(concluido) if concluido else None,
                  id=linha["id"])


class RepositorioReparosSQL:
    def __init__(self, banco: Banco):
        self._banco = banco

    def adicionar(self, reparo: Reparo) -> Reparo:
        cursor = self._banco.executar(
            "INSERT INTO reparo (material_codigo, descricao, registrado_por, aberto_em)"
            " VALUES (?, ?, ?, ?)",
            (reparo.material_codigo, reparo.descricao, reparo.registrado_por,
             reparo.aberto_em.isoformat()))
        return replace(reparo, id=cursor.lastrowid)

    def buscar_aberto(self, material_codigo: str) -> Reparo | None:
        linha = self._banco.executar(
            "SELECT * FROM reparo WHERE material_codigo = ? AND concluido_em IS NULL"
            " ORDER BY id DESC", (material_codigo,)).fetchone()
        return _para_reparo(linha) if linha else None

    def concluir(self, reparo_id: int, concluido_em: datetime) -> Reparo:
        self._banco.executar("UPDATE reparo SET concluido_em = ? WHERE id = ?",
                             (concluido_em.isoformat(), reparo_id))
        return _para_reparo(self._banco.executar("SELECT * FROM reparo WHERE id = ?",
                                                 (reparo_id,)).fetchone())

    def listar_abertos(self) -> list[Reparo]:
        linhas = self._banco.executar(
            "SELECT * FROM reparo WHERE concluido_em IS NULL ORDER BY id").fetchall()
        return [_para_reparo(l) for l in linhas]
