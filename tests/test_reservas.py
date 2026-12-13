"""H05 reservar material sem sobreposição e H06 cancelar reserva (RN04, C02). Unidade, com fakes."""
import unittest
from datetime import date

from locomat.materiais import EstadoMaterial as E
from locomat.materiais import MaterialNaoEncontrado
from locomat.reservas import ReservaConflitante, ReservaInvalida, ReservaService
from tests.dubles import RepositorioReservasEmMemoria, montar_materiais_em_memoria, transacao_nula


def dia(n: int) -> date:
    return date(2026, 12, n)


def montar():
    materiais, historico = montar_materiais_em_memoria()
    materiais.cadastrar("BOLA-001", "Bola de vôlei", "esportivo", "bom")
    materiais.cadastrar("SURDO-01", "Surdo", "instrumento_bateria", "bom")
    servico = ReservaService(materiais, historico, RepositorioReservasEmMemoria(), transacao_nula)
    return servico, materiais, historico


class ReservarTest(unittest.TestCase):
    def test_reserva_grava_o_periodo_e_registra_o_movimento(self):
        servico, materiais, historico = montar()
        reserva = servico.reservar("bola-001", "Ana", dia(10), dia(12), registrado_por="Weder")
        self.assertEqual((reserva.material_codigo, reserva.responsavel, reserva.inicio, reserva.fim),
                         ("BOLA-001", "Ana", dia(10), dia(12)))
        ultimo = historico.listar("BOLA-001")[-1]
        self.assertEqual((ultimo.tipo, ultimo.responsavel, ultimo.registrado_por),
                         ("reserva", "Ana", "Weder"))
        self.assertEqual(materiais.obter("BOLA-001").estado, E.RESERVADO)
        self.assertEqual(ultimo.estado_resultante, "reservado")

    def test_periodo_sobreposto_e_recusado_e_nao_e_gravado(self):  # RN04 e C02
        servico, _, historico = montar()
        servico.reservar("BOLA-001", "Ana", dia(10), dia(15))
        with self.assertRaises(ReservaConflitante) as ctx:
            servico.reservar("BOLA-001", "Beto", dia(15), dia(18))
        self.assertIn("Ana", str(ctx.exception))
        self.assertEqual(len(servico.listar_ativas()), 1)
        self.assertEqual([m.tipo for m in historico.listar("BOLA-001")], ["cadastro", "reserva"])

    def test_periodos_que_nao_se_tocam_sao_aceitos(self):
        servico, _, _ = montar()
        servico.reservar("BOLA-001", "Ana", dia(10), dia(15))
        servico.reservar("BOLA-001", "Beto", dia(16), dia(18))  # dia seguinte ao fim
        servico.reservar("BOLA-001", "Caio", dia(5), dia(9))    # véspera do início
        self.assertEqual(len(servico.listar_ativas()), 3)

    def test_outro_material_no_mesmo_periodo_e_aceito(self):
        servico, _, _ = montar()
        servico.reservar("BOLA-001", "Ana", dia(10), dia(15))
        servico.reservar("SURDO-01", "Beto", dia(10), dia(15))
        self.assertEqual(len(servico.listar_ativas()), 2)

    def test_periodo_de_um_dia_e_valido_e_fim_antes_do_inicio_nao(self):
        servico, _, _ = montar()
        self.assertEqual(servico.reservar("BOLA-001", "Ana", dia(10), dia(10)).fim, dia(10))
        with self.assertRaises(ReservaInvalida):
            servico.reservar("BOLA-001", "Beto", dia(12), dia(11))

    def test_responsavel_obrigatorio(self):
        servico, _, _ = montar()
        for responsavel in ("", "   ", None):
            with self.subTest(responsavel=responsavel):
                with self.assertRaises(ReservaInvalida):
                    servico.reservar("BOLA-001", responsavel, dia(10), dia(11))
        self.assertEqual(servico.listar_ativas(), [])

    def test_material_inexistente(self):
        servico, _, _ = montar()
        with self.assertRaises(MaterialNaoEncontrado):
            servico.reservar("NAO-EXISTE", "Ana", dia(10), dia(11))


class CancelarTest(unittest.TestCase):
    def test_cancelar_libera_o_periodo_e_registra_o_movimento(self):
        servico, materiais, historico = montar()
        reserva = servico.reservar("BOLA-001", "Ana", dia(10), dia(15))
        cancelada = servico.cancelar(reserva.id, registrado_por="Weder")
        self.assertTrue(cancelada.cancelada)
        self.assertEqual(servico.listar_ativas(), [])
        self.assertEqual(materiais.obter("BOLA-001").estado, E.DISPONIVEL)
        self.assertEqual(historico.listar("BOLA-001")[-1].tipo, "liberacao_reserva")
        servico.reservar("BOLA-001", "Beto", dia(12), dia(13))  # o período voltou a ficar livre

    def test_cancelar_reserva_inexistente_ou_ja_cancelada(self):
        servico, _, _ = montar()
        with self.assertRaises(ReservaInvalida):
            servico.cancelar(999)
        reserva = servico.reservar("BOLA-001", "Ana", dia(10), dia(15))
        servico.cancelar(reserva.id)
        with self.assertRaises(ReservaInvalida):
            servico.cancelar(reserva.id)


class ListarTest(unittest.TestCase):
    def test_listar_ativas_ordena_pelo_inicio(self):
        servico, _, _ = montar()
        servico.reservar("SURDO-01", "Beto", dia(20), dia(21))
        servico.reservar("BOLA-001", "Ana", dia(10), dia(11))
        self.assertEqual([r.responsavel for r in servico.listar_ativas()], ["Ana", "Beto"])


class LimitePorPessoaTest(unittest.TestCase):  # M03
    def test_quarta_reserva_ativa_da_mesma_pessoa_e_recusada(self):
        servico, materiais, _ = montar()
        materiais.cadastrar("REDE-01", "Rede", "esportivo", "bom")
        materiais.cadastrar("CONE-01", "Cone", "esportivo", "bom")
        servico.reservar("BOLA-001", "Ana", dia(1), dia(2))
        servico.reservar("SURDO-01", "Ana", dia(3), dia(4))
        servico.reservar("REDE-01", "Ana", dia(5), dia(6))
        with self.assertRaises(ReservaInvalida) as ctx:
            servico.reservar("CONE-01", "Ana", dia(7), dia(8))
        self.assertIn("limite de 3", str(ctx.exception))
        self.assertEqual(len(servico.listar_ativas()), 3)

    def test_depois_de_cancelar_pode_reservar_de_novo(self):
        servico, materiais, _ = montar()
        materiais.cadastrar("REDE-01", "Rede", "esportivo", "bom")
        a = servico.reservar("BOLA-001", "Ana", dia(1), dia(2))
        servico.reservar("SURDO-01", "Ana", dia(3), dia(4))
        servico.reservar("REDE-01", "Ana", dia(5), dia(6))
        servico.cancelar(a.id)
        servico.reservar("BOLA-001", "Ana", dia(7), dia(8))
        self.assertEqual(len(servico.listar_ativas()), 3)


if __name__ == "__main__":
    unittest.main()
