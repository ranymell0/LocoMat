"""MaterialService aplicando o ciclo do material (unidade, com fakes e relógio fixo)."""
import unittest

from locomat.materiais import EstadoMaterial as E
from locomat.materiais import MaterialNaoEncontrado, TransicaoInvalida
from tests.dubles import montar_materiais_em_memoria


def servico_com_bola():
    servico, historico = montar_materiais_em_memoria()
    servico.cadastrar("BOLA-001", "Bola de vôlei", "esportivo", "bom")
    return servico, historico


class EventosDoMaterialTest(unittest.TestCase):
    def test_emprestar_muda_o_estado_e_registra_o_movimento(self):
        servico, historico = servico_com_bola()
        material = servico.emprestar("BOLA-001", registrado_por="Rany", responsavel="Ana")
        self.assertEqual(material.estado, E.EMPRESTADO)
        self.assertEqual(servico.obter("BOLA-001").estado, E.EMPRESTADO)
        ultimo = historico.listar("BOLA-001")[-1]
        self.assertEqual((ultimo.tipo, ultimo.registrado_por, ultimo.responsavel,
                          ultimo.estado_resultante), ("emprestimo", "Rany", "Ana", "emprestado"))

    def test_devolver_volta_para_disponivel_e_registra_devolucao(self):
        servico, historico = servico_com_bola()
        servico.emprestar("BOLA-001", responsavel="Ana")
        servico.devolver("BOLA-001", registrado_por="Rany")
        self.assertEqual(servico.obter("BOLA-001").estado, E.DISPONIVEL)
        self.assertEqual([m.tipo for m in historico.listar("BOLA-001")],
                         ["cadastro", "emprestimo", "devolucao"])

    def test_material_emprestado_nao_pode_ser_emprestado_de_novo(self):
        servico, historico = servico_com_bola()
        servico.emprestar("BOLA-001", responsavel="Ana")
        with self.assertRaises(TransicaoInvalida):
            servico.emprestar("BOLA-001", responsavel="Beto")
        self.assertEqual(len(historico.listar("BOLA-001")), 2)  # recusa não gera movimento

    def test_material_em_manutencao_nao_pode_ser_emprestado(self):  # RN05
        servico, _ = servico_com_bola()
        servico.enviar_para_manutencao("BOLA-001")
        with self.assertRaises(TransicaoInvalida):
            servico.emprestar("BOLA-001", responsavel="Ana")

    def test_dano_e_reparo_registram_seus_movimentos(self):
        servico, historico = servico_com_bola()
        servico.enviar_para_manutencao("BOLA-001", registrado_por="Weder")
        self.assertEqual(servico.obter("BOLA-001").estado, E.EM_MANUTENCAO)
        servico.concluir_reparo("BOLA-001", registrado_por="Weder")
        self.assertEqual(servico.obter("BOLA-001").estado, E.DISPONIVEL)
        self.assertEqual([m.tipo for m in historico.listar("BOLA-001")],
                         ["cadastro", "dano", "conclusao_manutencao"])

    def test_concluir_reparo_so_vale_para_material_em_manutencao(self):
        servico, _ = servico_com_bola()
        with self.assertRaises(TransicaoInvalida):
            servico.concluir_reparo("BOLA-001")

    def test_codigo_e_normalizado_como_no_cadastro(self):
        servico, _ = servico_com_bola()
        self.assertEqual(servico.emprestar("  bola-001 ", responsavel="Ana").codigo, "BOLA-001")

    def test_material_inexistente_e_recusado(self):
        servico, _ = montar_materiais_em_memoria()
        with self.assertRaises(MaterialNaoEncontrado):
            servico.obter("NAO-EXISTE")
        with self.assertRaises(MaterialNaoEncontrado):
            servico.emprestar("NAO-EXISTE", responsavel="Ana")


if __name__ == "__main__":
    unittest.main()
