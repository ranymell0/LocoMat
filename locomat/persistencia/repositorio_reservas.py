from dataclasses import replace
from datetime import date

from locomat.persistencia.banco import Banco
from locomat.reservas import Reserva


def _para_reserva(linha) -> Reserva:
    return Reserva(material_codigo=linha["material_codigo"], responsavel=linha["responsavel"],
                   inicio=date.fromisoformat(linha["inicio"]), fim=date.fromisoformat(linha["fim"]),
                   registrado_por=linha["registrado_por"], cancelada=bool(linha["cancelada"]),
                   id=linha["id"])


class RepositorioReservasSQL:
    def __init__(self, banco: Banco):
        self._banco = banco

    def adicionar(self, reserva: Reserva) -> Reserva:
        cursor = self._banco.executar(
            "INSERT INTO reserva (material_codigo, responsavel, inicio, fim, registrado_por,"
            " cancelada) VALUES (?, ?, ?, ?, ?, ?)",
            (reserva.material_codigo, reserva.responsavel, reserva.inicio.isoformat(),
             reserva.fim.isoformat(), reserva.registrado_por, int(reserva.cancelada)))
        return replace(reserva, id=cursor.lastrowid)

    def buscar(self, reserva_id: int) -> Reserva | None:
        linha = self._banco.executar("SELECT * FROM reserva WHERE id = ?", (reserva_id,)).fetchone()
        return _para_reserva(linha) if linha else None

    def cancelar(self, reserva_id: int) -> Reserva:
        cursor = self._banco.executar("UPDATE reserva SET cancelada = 1 WHERE id = ?", (reserva_id,))
        if cursor.rowcount == 0:
            raise KeyError(reserva_id)
        return self.buscar(reserva_id)

    def listar_ativas_por_material(self, material_codigo: str) -> list[Reserva]:
        linhas = self._banco.executar(
            "SELECT * FROM reserva WHERE material_codigo = ? AND cancelada = 0"
            " ORDER BY inicio, id", (material_codigo,)).fetchall()
        return [_para_reserva(l) for l in linhas]

    def listar_ativas(self) -> list[Reserva]:
        linhas = self._banco.executar(
            "SELECT * FROM reserva WHERE cancelada = 0 ORDER BY inicio, id").fetchall()
        return [_para_reserva(l) for l in linhas]

    def contar_ativas_por_responsavel(self, responsavel: str) -> int:
        linha = self._banco.executar(
            "SELECT COUNT(*) AS total FROM reserva WHERE cancelada = 0"
            " AND lower(responsavel) = lower(?)", (responsavel,)).fetchone()
        return int(linha["total"])
