"""Integração: manutencao + materiais + historico + SQLite em memória (banco de teste)."""
import sqlite3
import unittest
from datetime import datetime, timezone

from locomat.historico import HistoricoService
from locomat.manutencao import ManutencaoService
from locomat.materiais import EstadoMaterial as E
from locomat.materiais import MaterialService, TransicaoInvalida
from locomat.persistencia import (
    Banco,
    RepositorioHistoricoSQL,
    RepositorioMateriaisSQL,
    RepositorioReparosSQL,
)
from tests.dubles import relogio_fixo

AGORA = datetime(2026, 11, 21, 9, 30, tzinfo=timezone.utc)


def montar():
    banco = Banco(":memory:")
    banco.criar_esquema()
    historico = HistoricoService(RepositorioHistoricoSQL(banco), relogio_fixo())
    materiais = MaterialService(RepositorioMateriaisSQL(banco), historico, banco.transacao)
    manutencao = ManutencaoService(materiais, RepositorioReparosSQL(banco), banco.transacao,
                                   relogio_fixo(AGORA))
    materiais.cadastrar("SURDO-01", "Surdo", "instrumento_bateria", "bom")
    return banco, materiais, manutencao, historico


class ManutencaoComPersistenciaTest(unittest.TestCase):
    def test_dano_e_reparo_percorrem_o_ciclo_no_banco(self):
        _, materiais, manutencao, historico = montar()
        manutencao.registrar_dano("SURDO-01", "Pele rasgada", "Weder")
        self.assertEqual([r.descricao for r in manutencao.listar_em_aberto()], ["Pele rasgada"])
        self.assertEqual(materiais.obter("SURDO-01").estado, E.EM_MANUTENCAO)

        reparo = manutencao.concluir_reparo("SURDO-01", "Weder")
        self.assertEqual(reparo.concluido_em, AGORA)
        self.assertEqual(manutencao.listar_em_aberto(), [])
        self.assertEqual(materiais.obter("SURDO-01").estado, E.DISPONIVEL)
        self.assertEqual([m.tipo for m in historico.listar("SURDO-01")],
                         ["cadastro", "dano", "conclusao_manutencao"])

    def test_se_o_registro_do_reparo_falha_o_material_nao_vai_para_manutencao(self):
        banco, materiais, manutencao, _ = montar()
        banco.executar("DROP TABLE reparo")  # força falha na gravação do reparo
        with self.assertRaises(sqlite3.OperationalError):
            manutencao.registrar_dano("SURDO-01", "Pele rasgada")
        self.assertEqual(materiais.obter("SURDO-01").estado, E.DISPONIVEL)

    def test_recusa_de_transicao_nao_cria_reparo(self):
        banco, _, manutencao, _ = montar()
        with self.assertRaises(TransicaoInvalida):
            manutencao.concluir_reparo("SURDO-01")
        self.assertEqual(banco.executar("SELECT COUNT(*) FROM reparo").fetchone()[0], 0)


if __name__ == "__main__":
    unittest.main()
