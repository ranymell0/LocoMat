"""Integração: MaterialService + HistoricoService + persistência SQLite (banco de teste em memória)."""
import unittest

from locomat.historico import HistoricoService
from locomat.materiais import EstadoMaterial as E
from locomat.materiais import MaterialService, TransicaoInvalida
from locomat.persistencia import Banco, RepositorioHistoricoSQL, RepositorioMateriaisSQL
from tests.dubles import relogio_fixo


def montar():
    banco = Banco(":memory:")
    banco.criar_esquema()
    historico = HistoricoService(RepositorioHistoricoSQL(banco), relogio_fixo())
    servico = MaterialService(RepositorioMateriaisSQL(banco), historico, banco.transacao)
    return banco, servico, historico


class CicloComPersistenciaTest(unittest.TestCase):
    def test_estado_e_movimento_sao_gravados_no_banco(self):
        _, servico, historico = montar()
        servico.cadastrar("SURDO-01", "Surdo", "instrumento_bateria", "bom")
        servico.emprestar("SURDO-01", registrado_por="Rany", responsavel="Ana")
        self.assertEqual([m.codigo for m in servico.listar(estado="emprestado")], ["SURDO-01"])
        self.assertEqual(servico.listar(estado="disponivel"), [])
        self.assertEqual([m.tipo for m in historico.listar("SURDO-01")], ["cadastro", "emprestimo"])

    def test_se_o_historico_falha_o_estado_nao_muda(self):  # C04
        banco, servico, historico = montar()
        servico.cadastrar("SURDO-01", "Surdo", "instrumento_bateria", "bom")

        def falhar(*args, **kwargs):
            raise RuntimeError("falha simulada")

        historico.registrar = falhar
        with self.assertRaises(RuntimeError):
            servico.emprestar("SURDO-01", responsavel="Ana")
        self.assertEqual(servico.obter("SURDO-01").estado, E.DISPONIVEL)

    def test_transicao_invalida_nao_altera_o_banco(self):
        banco, servico, _ = montar()
        servico.cadastrar("SURDO-01", "Surdo", "instrumento_bateria", "bom")
        with self.assertRaises(TransicaoInvalida):
            servico.concluir_reparo("SURDO-01")
        estado = banco.executar("SELECT estado FROM material WHERE codigo = 'SURDO-01'").fetchone()[0]
        self.assertEqual(estado, "disponivel")


if __name__ == "__main__":
    unittest.main()
