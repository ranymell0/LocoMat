"""Integração: reservas + materiais + historico + SQLite em memória (banco de teste). Cenário C02."""
import unittest
from datetime import date

from locomat.historico import HistoricoService
from locomat.materiais import MaterialService
from locomat.persistencia import (
    Banco,
    RepositorioHistoricoSQL,
    RepositorioMateriaisSQL,
    RepositorioReservasSQL,
)
from locomat.reservas import ReservaConflitante, ReservaService
from tests.dubles import relogio_fixo


def dia(n: int) -> date:
    return date(2026, 12, n)


def montar():
    banco = Banco(":memory:")
    banco.criar_esquema()
    historico = HistoricoService(RepositorioHistoricoSQL(banco), relogio_fixo())
    materiais = MaterialService(RepositorioMateriaisSQL(banco), historico, banco.transacao)
    reservas = ReservaService(materiais, historico, RepositorioReservasSQL(banco), banco.transacao)
    materiais.cadastrar("BOLA-001", "Bola", "esportivo", "bom")
    return banco, reservas, historico


class ReservasComPersistenciaTest(unittest.TestCase):
    def test_reserva_e_movimento_sao_gravados_e_a_sobreposicao_e_barrada_no_banco(self):
        banco, reservas, historico = montar()
        reservas.reservar("BOLA-001", "Ana", dia(10), dia(15), "Weder")
        with self.assertRaises(ReservaConflitante):
            reservas.reservar("BOLA-001", "Beto", dia(14), dia(16))
        self.assertEqual(banco.executar("SELECT COUNT(*) FROM reserva").fetchone()[0], 1)
        self.assertEqual([(m.tipo, m.responsavel) for m in historico.listar("BOLA-001")],
                         [("cadastro", None), ("reserva", "Ana")])

    def test_cancelamento_libera_o_periodo_no_banco(self):
        _, reservas, _ = montar()
        reserva = reservas.reservar("BOLA-001", "Ana", dia(10), dia(15))
        reservas.cancelar(reserva.id)
        nova = reservas.reservar("BOLA-001", "Beto", dia(10), dia(15))
        self.assertEqual([r.id for r in reservas.listar_ativas()], [nova.id])

    def test_se_o_historico_falha_a_reserva_nao_e_gravada(self):  # C02 e C04
        banco, reservas, historico = montar()

        def falhar(*args, **kwargs):
            raise RuntimeError("falha simulada")

        historico.registrar = falhar
        with self.assertRaises(RuntimeError):
            reservas.reservar("BOLA-001", "Ana", dia(10), dia(15))
        self.assertEqual(banco.executar("SELECT COUNT(*) FROM reserva").fetchone()[0], 0)


if __name__ == "__main__":
    unittest.main()
