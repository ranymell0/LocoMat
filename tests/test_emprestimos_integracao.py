"""Integração: emprestimos + materiais + historico + SQLite em memória (banco de teste)."""
import sqlite3
import unittest
from datetime import date

from locomat.emprestimos import EmprestimoService, PrazoPadrao
from locomat.historico import HistoricoService
from locomat.materiais import EstadoMaterial as E
from locomat.materiais import MaterialService
from locomat.persistencia import (
    Banco,
    RepositorioEmprestimosSQL,
    RepositorioHistoricoSQL,
    RepositorioMateriaisSQL,
)
from tests.dubles import relogio_fixo


def montar(hoje=date(2026, 11, 20)):
    banco = Banco(":memory:")
    banco.criar_esquema()
    historico = HistoricoService(RepositorioHistoricoSQL(banco), relogio_fixo())
    materiais = MaterialService(RepositorioMateriaisSQL(banco), historico, banco.transacao)
    dia = {"hoje": hoje}
    emprestimos = EmprestimoService(materiais, RepositorioEmprestimosSQL(banco), banco.transacao,
                                    PrazoPadrao(), lambda: dia["hoje"])
    materiais.cadastrar("BOLA-001", "Bola", "esportivo", "bom")
    return banco, materiais, emprestimos, historico, dia


class EmprestimoComPersistenciaTest(unittest.TestCase):
    def test_emprestar_e_devolver_gravam_estado_emprestimo_e_movimentos(self):
        _, materiais, emprestimos, historico, dia = montar()
        emprestimos.emprestar("BOLA-001", "Ana", "Marco")
        self.assertEqual(materiais.obter("BOLA-001").estado, E.EMPRESTADO)
        (ativo,) = emprestimos.listar_ativos()
        self.assertEqual((ativo.responsavel, ativo.retirado_em, ativo.prazo),
                         ("Ana", date(2026, 11, 20), date(2026, 11, 27)))

        dia["hoje"] = date(2026, 11, 29)
        devolvido = emprestimos.devolver("BOLA-001", "Marco")
        self.assertEqual(emprestimos.dias_de_atraso(devolvido), 2)
        self.assertEqual(emprestimos.listar_ativos(), [])
        self.assertEqual(materiais.obter("BOLA-001").estado, E.DISPONIVEL)
        self.assertEqual([(m.tipo, m.responsavel) for m in historico.listar("BOLA-001")],
                         [("cadastro", None), ("emprestimo", "Ana"), ("devolucao", "Ana")])

    def test_se_o_registro_do_emprestimo_falha_o_material_continua_disponivel(self):  # C04
        banco, materiais, emprestimos, historico, _ = montar()
        banco.executar("DROP TABLE emprestimo")
        with self.assertRaises(sqlite3.OperationalError):
            emprestimos.emprestar("BOLA-001", "Ana")
        self.assertEqual(materiais.obter("BOLA-001").estado, E.DISPONIVEL)
        self.assertEqual([m.tipo for m in historico.listar("BOLA-001")], ["cadastro"])

    def test_material_pode_ser_emprestado_de_novo_depois_da_devolucao(self):
        _, _, emprestimos, _, _ = montar()
        emprestimos.emprestar("BOLA-001", "Ana")
        emprestimos.devolver("BOLA-001")
        emprestimos.emprestar("BOLA-001", "Beto")
        self.assertEqual([e.responsavel for e in emprestimos.listar_ativos()], ["Beto"])


if __name__ == "__main__":
    unittest.main()
