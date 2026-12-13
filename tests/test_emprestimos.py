"""H03 registrar empréstimo e H04 registrar devolução. Unidade, com fakes e relógio controlado."""
import unittest
from datetime import date

from locomat.emprestimos import EmprestimoInvalido, EmprestimoService, PrazoPadrao, PrazoPorTipo
from locomat.materiais import EstadoMaterial as E
from locomat.materiais import MaterialNaoEncontrado, TipoMaterial, TransicaoInvalida
from tests.dubles import (
    RepositorioEmprestimosEmMemoria,
    montar_materiais_em_memoria,
    transacao_nula,
)


class Calendario:
    """Relógio de teste que o teste move para frente (determinístico)."""

    def __init__(self, hoje: date):
        self.hoje = hoje

    def __call__(self) -> date:
        return self.hoje


def montar(politica=None, hoje=date(2026, 11, 20)):
    materiais, historico = montar_materiais_em_memoria()
    materiais.cadastrar("BOLA-001", "Bola de vôlei", "esportivo", "bom")
    calendario = Calendario(hoje)
    servico = EmprestimoService(materiais, RepositorioEmprestimosEmMemoria(), transacao_nula,
                                politica or PrazoPadrao(), calendario)
    return servico, materiais, historico, calendario


class RegistrarEmprestimoTest(unittest.TestCase):
    def test_emprestimo_grava_prazo_marca_material_e_registra_movimento(self):
        servico, materiais, historico, _ = montar()
        emprestimo = servico.emprestar("bola-001", "Ana", registrado_por="Marco")
        self.assertEqual((emprestimo.material_codigo, emprestimo.responsavel), ("BOLA-001", "Ana"))
        self.assertEqual((emprestimo.retirado_em, emprestimo.prazo, emprestimo.devolvido_em),
                         (date(2026, 11, 20), date(2026, 11, 27), None))
        self.assertEqual(materiais.obter("BOLA-001").estado, E.EMPRESTADO)
        ultimo = historico.listar("BOLA-001")[-1]
        self.assertEqual((ultimo.tipo, ultimo.responsavel, ultimo.registrado_por),
                         ("emprestimo", "Ana", "Marco"))

    def test_responsavel_e_obrigatorio(self):
        for responsavel in ("", "   ", None):
            with self.subTest(responsavel=responsavel):
                servico, materiais, _, _ = montar()
                with self.assertRaises(EmprestimoInvalido):
                    servico.emprestar("BOLA-001", responsavel)
                self.assertEqual(materiais.obter("BOLA-001").estado, E.DISPONIVEL)

    def test_material_emprestado_nao_pode_ser_emprestado_de_novo(self):
        servico, _, _, _ = montar()
        servico.emprestar("BOLA-001", "Ana")
        with self.assertRaises(TransicaoInvalida):
            servico.emprestar("BOLA-001", "Beto")
        self.assertEqual(len(servico.listar_ativos()), 1)

    def test_material_em_manutencao_nao_pode_ser_emprestado(self):  # RN05
        servico, materiais, _, _ = montar()
        materiais.enviar_para_manutencao("BOLA-001")
        with self.assertRaises(TransicaoInvalida):
            servico.emprestar("BOLA-001", "Ana")
        self.assertEqual(servico.listar_ativos(), [])

    def test_material_inexistente(self):
        servico, _, _, _ = montar()
        with self.assertRaises(MaterialNaoEncontrado):
            servico.emprestar("NAO-EXISTE", "Ana")

    def test_o_prazo_vem_da_politica_injetada(self):  # Strategy: troca sem mexer no serviço
        class PrazoDeDoisDias:
            def prazo_devolucao(self, retirada, material):
                return date(2026, 11, 22)

            def dias_de_atraso(self, prazo, hoje):
                return 99

        servico, _, _, _ = montar(politica=PrazoDeDoisDias())
        emprestimo = servico.emprestar("BOLA-001", "Ana")
        self.assertEqual(emprestimo.prazo, date(2026, 11, 22))
        self.assertEqual(servico.dias_de_atraso(emprestimo), 99)


class RegistrarDevolucaoTest(unittest.TestCase):
    def test_devolucao_libera_o_material_e_registra_movimento(self):
        servico, materiais, historico, calendario = montar()
        servico.emprestar("BOLA-001", "Ana")
        calendario.hoje = date(2026, 11, 22)
        devolvido = servico.devolver("BOLA-001", registrado_por="Marco")
        self.assertEqual(devolvido.devolvido_em, date(2026, 11, 22))
        self.assertEqual(materiais.obter("BOLA-001").estado, E.DISPONIVEL)
        self.assertEqual(servico.listar_ativos(), [])
        ultimo = historico.listar("BOLA-001")[-1]
        self.assertEqual((ultimo.tipo, ultimo.responsavel), ("devolucao", "Ana"))

    def test_devolucao_sem_emprestimo_em_aberto_e_recusada(self):
        servico, _, _, _ = montar()
        with self.assertRaises(EmprestimoInvalido):
            servico.devolver("BOLA-001")

    def test_atraso_da_devolucao_usa_a_data_devolvida(self):
        servico, _, _, calendario = montar()
        servico.emprestar("BOLA-001", "Ana")  # prazo: 27/11
        calendario.hoje = date(2026, 11, 30)
        devolvido = servico.devolver("BOLA-001")
        self.assertEqual(servico.dias_de_atraso(devolvido), 3)
        calendario.hoje = date(2026, 12, 15)  # o tempo passar depois da devolução não muda o atraso
        self.assertEqual(servico.dias_de_atraso(devolvido), 3)


class ListarAtrasadosTest(unittest.TestCase):
    def test_atrasado_so_depois_do_prazo(self):  # limites: no dia do prazo e no dia seguinte
        servico, materiais, _, calendario = montar()
        materiais.cadastrar("SURDO-01", "Surdo", "instrumento_bateria", "bom")
        servico.emprestar("BOLA-001", "Ana")   # prazo 27/11
        servico.emprestar("SURDO-01", "Beto")  # prazo 27/11
        calendario.hoje = date(2026, 11, 27)
        self.assertEqual(servico.listar_atrasados(), [])
        calendario.hoje = date(2026, 11, 28)
        self.assertEqual({e.material_codigo for e in servico.listar_atrasados()},
                         {"BOLA-001", "SURDO-01"})

    def test_devolvido_nao_aparece_como_atrasado(self):
        servico, _, _, calendario = montar()
        servico.emprestar("BOLA-001", "Ana")
        servico.devolver("BOLA-001")
        calendario.hoje = date(2026, 12, 30)
        self.assertEqual(servico.listar_atrasados(), [])

    def test_atrasados_agrupados_por_responsavel(self):  # M02
        servico, materiais, _, calendario = montar()
        materiais.cadastrar("SURDO-01", "Surdo", "instrumento_bateria", "bom")
        materiais.cadastrar("REDE-01", "Rede", "esportivo", "bom")
        servico.emprestar("BOLA-001", "Ana")
        servico.emprestar("SURDO-01", "Beto")
        servico.emprestar("REDE-01", "Ana")
        calendario.hoje = date(2026, 11, 28)
        grupos = servico.atrasados_por_responsavel()
        self.assertEqual([nome for nome, _ in grupos], ["Ana", "Beto"])
        self.assertEqual({e.material_codigo for e, _ in dict(grupos)["Ana"]},
                         {"BOLA-001", "REDE-01"})
        self.assertEqual(dict(grupos)["Beto"][0][1], 1)


class PrazoPorTipoNoEmprestimoTest(unittest.TestCase):  # M01 ponta a ponta
    def test_instrumento_recebe_prazo_de_um_dia(self):
        politica = PrazoPorTipo({
            TipoMaterial.ESPORTIVO: 7,
            TipoMaterial.INSTRUMENTO_BATERIA: 1,
        })
        servico, materiais, _, _ = montar(politica=politica)
        materiais.cadastrar("SURDO-01", "Surdo", "instrumento_bateria", "bom")
        emprestimo = servico.emprestar("SURDO-01", "Ana")
        self.assertEqual(emprestimo.prazo, date(2026, 11, 21))


if __name__ == "__main__":
    unittest.main()
