"""RN04: duas reservas do mesmo material não podem se sobrepor (dias inclusivos nas duas pontas).

Reserva de referência: de 10 a 15 de dezembro. Partições: antes, encostando no início, dentro,
cobrindo, encostando no fim e depois. Valores-limite: o dia 9 e o 16 (livres), o 10 e o 15 (ocupados).
"""
import unittest
from datetime import date

from locomat.reservas import sobrepoe


def dia(n: int) -> date:
    return date(2026, 12, n)


REFERENCIA = (dia(10), dia(15))

CASOS = {
    "bem antes": ((dia(1), dia(5)), False),
    "termina na véspera do início": ((dia(5), dia(9)), False),
    "termina no primeiro dia": ((dia(5), dia(10)), True),
    "começa dentro e termina fora": ((dia(12), dia(20)), True),
    "um dia dentro": ((dia(12), dia(12)), True),
    "idêntica": ((dia(10), dia(15)), True),
    "cobre a referência": ((dia(5), dia(20)), True),
    "começa no último dia": ((dia(15), dia(20)), True),
    "começa no dia seguinte ao fim": ((dia(16), dia(20)), False),
    "bem depois": ((dia(25), dia(28)), False),
}


class SobreposicaoDeReservasTest(unittest.TestCase):
    def test_casos_por_particao_e_limite(self):
        for nome, (outra, esperado) in CASOS.items():
            with self.subTest(caso=nome):
                self.assertEqual(sobrepoe(*REFERENCIA, *outra), esperado)

    def test_a_regra_e_simetrica(self):
        for nome, (outra, esperado) in CASOS.items():
            with self.subTest(caso=nome):
                self.assertEqual(sobrepoe(*outra, *REFERENCIA), esperado)

    def test_dois_periodos_de_um_dia(self):
        self.assertTrue(sobrepoe(dia(10), dia(10), dia(10), dia(10)))
        self.assertFalse(sobrepoe(dia(10), dia(10), dia(11), dia(11)))


if __name__ == "__main__":
    unittest.main()
