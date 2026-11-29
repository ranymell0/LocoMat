"""H07 registrar dano e H08 concluir reparo (RN05). Unidade, com fakes e relógio fixo."""
import unittest
from datetime import datetime, timezone

from locomat.manutencao import ManutencaoInvalida, ManutencaoService
from locomat.materiais import EstadoMaterial as E
from locomat.materiais import MaterialNaoEncontrado, TransicaoInvalida
from tests.dubles import (
    RepositorioReparosEmMemoria,
    montar_materiais_em_memoria,
    relogio_fixo,
    transacao_nula,
)

AGORA = datetime(2026, 11, 21, 9, 30, tzinfo=timezone.utc)


def montar():
    materiais, historico = montar_materiais_em_memoria()
    materiais.cadastrar("SURDO-01", "Surdo de marcação", "instrumento_bateria", "bom")
    servico = ManutencaoService(materiais, RepositorioReparosEmMemoria(), transacao_nula,
                                relogio_fixo(AGORA))
    return servico, materiais, historico


class RegistrarDanoTest(unittest.TestCase):
    def test_dano_leva_o_material_para_manutencao_e_abre_o_reparo(self):
        servico, materiais, historico = montar()
        reparo = servico.registrar_dano("surdo-01", "Pele rasgada", registrado_por="Weder")
        self.assertEqual((reparo.material_codigo, reparo.descricao), ("SURDO-01", "Pele rasgada"))
        self.assertEqual((reparo.aberto_em, reparo.concluido_em), (AGORA, None))
        self.assertEqual(materiais.obter("SURDO-01").estado, E.EM_MANUTENCAO)
        ultimo = historico.listar("SURDO-01")[-1]
        self.assertEqual((ultimo.tipo, ultimo.registrado_por), ("dano", "Weder"))

    def test_descricao_obrigatoria(self):
        servico, materiais, _ = montar()
        for descricao in ("", "   ", None):
            with self.subTest(descricao=descricao):
                with self.assertRaises(ManutencaoInvalida):
                    servico.registrar_dano("SURDO-01", descricao)
        self.assertEqual(materiais.obter("SURDO-01").estado, E.DISPONIVEL)

    def test_limites_do_tamanho_da_descricao(self):
        for tamanho, aceita in ((1, True), (200, True), (201, False)):
            with self.subTest(tamanho=tamanho):
                servico, _, _ = montar()
                if aceita:
                    self.assertEqual(len(servico.registrar_dano("SURDO-01", "x" * tamanho).descricao),
                                     tamanho)
                else:
                    with self.assertRaises(ManutencaoInvalida):
                        servico.registrar_dano("SURDO-01", "x" * tamanho)

    def test_material_emprestado_tambem_pode_ser_enviado_para_manutencao(self):
        servico, materiais, _ = montar()
        materiais.emprestar("SURDO-01", responsavel="Ana")
        servico.registrar_dano("SURDO-01", "Quebrou no ensaio")
        self.assertEqual(materiais.obter("SURDO-01").estado, E.EM_MANUTENCAO)

    def test_material_ja_em_manutencao_nao_abre_segundo_reparo(self):
        servico, _, _ = montar()
        servico.registrar_dano("SURDO-01", "Pele rasgada")
        with self.assertRaises(TransicaoInvalida):
            servico.registrar_dano("SURDO-01", "Outro dano")
        self.assertEqual(len(servico.listar_em_aberto()), 1)

    def test_material_inexistente(self):
        servico, _, _ = montar()
        with self.assertRaises(MaterialNaoEncontrado):
            servico.registrar_dano("NAO-EXISTE", "Qualquer")


class ConcluirReparoTest(unittest.TestCase):
    def test_concluir_devolve_o_material_ao_estoque(self):  # RN05
        servico, materiais, historico = montar()
        servico.registrar_dano("SURDO-01", "Pele rasgada")
        reparo = servico.concluir_reparo("SURDO-01", registrado_por="Weder")
        self.assertEqual(reparo.concluido_em, AGORA)
        self.assertEqual(materiais.obter("SURDO-01").estado, E.DISPONIVEL)
        self.assertEqual([m.tipo for m in historico.listar("SURDO-01")],
                         ["cadastro", "dano", "conclusao_manutencao"])
        self.assertEqual(servico.listar_em_aberto(), [])

    def test_so_conclui_reparo_de_material_em_manutencao(self):
        servico, _, _ = montar()
        with self.assertRaises(TransicaoInvalida):
            servico.concluir_reparo("SURDO-01")

    def test_listar_em_aberto_mostra_so_reparos_nao_concluidos(self):
        servico, materiais, _ = montar()
        materiais.cadastrar("BOLA-001", "Bola", "esportivo", "bom")
        servico.registrar_dano("SURDO-01", "Pele rasgada")
        servico.registrar_dano("BOLA-001", "Furada")
        servico.concluir_reparo("SURDO-01")
        self.assertEqual([r.material_codigo for r in servico.listar_em_aberto()], ["BOLA-001"])


if __name__ == "__main__":
    unittest.main()
