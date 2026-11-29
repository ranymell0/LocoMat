"""Padrão State (Rany): cada estado do material decide quais eventos aceita (RN03 e RN05).

Casos escolhidos por partição: uma célula da matriz estado x evento para cada transição
permitida e todas as demais células, que devem ser recusadas.
"""
import unittest

from locomat.materiais import EstadoMaterial as E
from locomat.materiais import TransicaoInvalida, estado_de

EVENTOS = ("emprestar", "reservar", "devolver", "enviar_para_manutencao", "concluir_reparo")

PERMITIDAS = {
    (E.DISPONIVEL, "emprestar"): E.EMPRESTADO,
    (E.DISPONIVEL, "reservar"): E.RESERVADO,
    (E.DISPONIVEL, "enviar_para_manutencao"): E.EM_MANUTENCAO,
    (E.RESERVADO, "emprestar"): E.EMPRESTADO,
    (E.RESERVADO, "devolver"): E.DISPONIVEL,
    (E.RESERVADO, "enviar_para_manutencao"): E.EM_MANUTENCAO,
    (E.EMPRESTADO, "devolver"): E.DISPONIVEL,
    (E.EMPRESTADO, "enviar_para_manutencao"): E.EM_MANUTENCAO,
    (E.EM_MANUTENCAO, "concluir_reparo"): E.DISPONIVEL,
}


class EstadosDoMaterialTest(unittest.TestCase):
    def test_cada_estado_conhece_o_proprio_valor(self):
        for estado in E:
            with self.subTest(estado=estado):
                self.assertEqual(estado_de(estado).valor, estado)

    def test_transicoes_permitidas_levam_ao_estado_esperado(self):
        for (origem, evento), destino in PERMITIDAS.items():
            with self.subTest(origem=origem, evento=evento):
                self.assertEqual(getattr(estado_de(origem), evento)().valor, destino)

    def test_todas_as_outras_combinacoes_sao_recusadas(self):
        for origem in E:
            for evento in EVENTOS:
                if (origem, evento) in PERMITIDAS:
                    continue
                with self.subTest(origem=origem, evento=evento):
                    with self.assertRaises(TransicaoInvalida):
                        getattr(estado_de(origem), evento)()

    def test_mensagem_de_recusa_diz_o_estado_e_o_evento(self):
        with self.assertRaises(TransicaoInvalida) as ctx:
            estado_de(E.EM_MANUTENCAO).emprestar()
        self.assertIn("em manutenção", str(ctx.exception))
        self.assertIn("emprestar", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
