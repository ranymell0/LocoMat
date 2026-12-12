"""Padrão Strategy (Marco): política de prazo e de atraso do empréstimo (RN01 e RN02).

Partições do atraso: antes do prazo, no dia do prazo e depois do prazo; os valores-limite
são a véspera, o próprio dia e o dia seguinte.
"""
import unittest
from datetime import date

from locomat.emprestimos import PrazoPadrao, PrazoPorTipo
from locomat.materiais import Conservacao, Material, TipoMaterial

BOLA = Material("BOLA-001", "Bola", TipoMaterial.ESPORTIVO, Conservacao.BOM)
SURDO = Material("SURDO-01", "Surdo", TipoMaterial.INSTRUMENTO_BATERIA, Conservacao.BOM)


class PrazoDeDevolucaoTest(unittest.TestCase):  # RN01
    def test_prazo_padrao_e_de_sete_dias_para_qualquer_tipo(self):
        politica = PrazoPadrao()
        for material in (BOLA, SURDO):
            with self.subTest(tipo=material.tipo):
                self.assertEqual(politica.prazo_devolucao(date(2026, 11, 20), material),
                                 date(2026, 11, 27))

    def test_prazo_atravessa_virada_de_mes_e_de_ano(self):
        self.assertEqual(PrazoPadrao().prazo_devolucao(date(2026, 12, 28), BOLA), date(2027, 1, 4))

    def test_prazo_configuravel_com_limite_inferior_de_um_dia(self):
        self.assertEqual(PrazoPadrao(dias=1).prazo_devolucao(date(2026, 11, 20), BOLA),
                         date(2026, 11, 21))
        for invalido in (0, -1):
            with self.subTest(dias=invalido):
                with self.assertRaises(ValueError):
                    PrazoPadrao(dias=invalido)


class PrazoPorTipoTest(unittest.TestCase):  # M01
    def setUp(self):
        self.politica = PrazoPorTipo({
            TipoMaterial.ESPORTIVO: 7,
            TipoMaterial.INSTRUMENTO_BATERIA: 1,
        })

    def test_esportivo_tem_prazo_de_sete_dias(self):
        self.assertEqual(self.politica.prazo_devolucao(date(2026, 11, 20), BOLA),
                         date(2026, 11, 27))

    def test_instrumento_tem_prazo_de_um_dia(self):
        self.assertEqual(self.politica.prazo_devolucao(date(2026, 11, 20), SURDO),
                         date(2026, 11, 21))

    def test_tipo_sem_entrada_usa_o_padrao(self):
        so_esportivo = PrazoPorTipo({TipoMaterial.ESPORTIVO: 7}, padrao=5)
        self.assertEqual(so_esportivo.prazo_devolucao(date(2026, 11, 20), SURDO),
                         date(2026, 11, 25))

    def test_atraso_respeita_o_prazo_curto_do_instrumento(self):
        prazo = self.politica.prazo_devolucao(date(2026, 11, 20), SURDO)  # 21/11
        self.assertEqual(self.politica.dias_de_atraso(prazo, date(2026, 11, 21)), 0)
        self.assertEqual(self.politica.dias_de_atraso(prazo, date(2026, 11, 22)), 1)
        self.assertEqual(self.politica.dias_de_atraso(prazo, date(2026, 11, 24)), 3)

    def test_prazo_invalido_na_tabela_e_recusado(self):
        with self.assertRaises(ValueError):
            PrazoPorTipo({TipoMaterial.ESPORTIVO: 0})


class AtrasoTest(unittest.TestCase):  # RN02
    PRAZO = date(2026, 11, 27)

    def test_valores_limite_em_torno_do_prazo(self):
        casos = {
            date(2026, 11, 26): 0,  # véspera do prazo
            date(2026, 11, 27): 0,  # no dia do prazo ainda não há atraso
            date(2026, 11, 28): 1,  # primeiro dia de atraso
            date(2026, 11, 30): 3,  # vários dias depois
        }
        politica = PrazoPadrao()
        for hoje, esperado in casos.items():
            with self.subTest(hoje=hoje):
                self.assertEqual(politica.dias_de_atraso(self.PRAZO, hoje), esperado)


if __name__ == "__main__":
    unittest.main()
