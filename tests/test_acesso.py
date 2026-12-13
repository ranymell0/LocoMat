"""RN06: responsáveis autorizados (módulo acesso)."""
import unittest
from datetime import date

from locomat.acesso import AcessoNegado, CadastroAcesso
from locomat.emprestimos import EmprestimoInvalido, EmprestimoService, PrazoPadrao
from locomat.reservas import ReservaInvalida, ReservaService
from tests.dubles import (
    RepositorioEmprestimosEmMemoria,
    RepositorioReservasEmMemoria,
    montar_materiais_em_memoria,
    transacao_nula,
)


class CadastroAcessoTest(unittest.TestCase):
    def test_autoriza_pelo_nome_sem_distinguir_maiusculas(self):
        acesso = CadastroAcesso(["Ana", "Beto"])
        self.assertTrue(acesso.autorizado(" ana "))
        self.assertFalse(acesso.autorizado("Caio"))
        self.assertEqual(acesso.listar(), ["ana", "beto"])

    def test_cadastrar_e_exigir(self):
        acesso = CadastroAcesso()
        self.assertEqual(acesso.cadastrar("  Lucas "), "lucas")
        self.assertEqual(acesso.exigir("Lucas"), "Lucas")
        with self.assertRaises(AcessoNegado):
            acesso.exigir("Desconhecido")
        with self.assertRaises(AcessoNegado):
            acesso.exigir("  ")


class EmprestimoComAcessoTest(unittest.TestCase):
    def test_recusa_responsavel_nao_autorizado(self):
        materiais, _ = montar_materiais_em_memoria()
        materiais.cadastrar("BOLA-001", "Bola", "esportivo", "bom")
        acesso = CadastroAcesso(["Ana"])
        servico = EmprestimoService(materiais, RepositorioEmprestimosEmMemoria(), transacao_nula,
                                    PrazoPadrao(), lambda: date(2026, 11, 20), acesso)
        with self.assertRaises(EmprestimoInvalido) as ctx:
            servico.emprestar("BOLA-001", "Intruso")
        self.assertIn("não está autorizado", str(ctx.exception))
        servico.emprestar("BOLA-001", "Ana")


class ReservaComAcessoTest(unittest.TestCase):
    def test_recusa_responsavel_nao_autorizado(self):
        materiais, historico = montar_materiais_em_memoria()
        materiais.cadastrar("BOLA-001", "Bola", "esportivo", "bom")
        acesso = CadastroAcesso(["Ana"])
        servico = ReservaService(materiais, historico, RepositorioReservasEmMemoria(),
                                 transacao_nula, acesso)
        with self.assertRaises(ReservaInvalida):
            servico.reservar("BOLA-001", "Intruso", date(2026, 12, 10), date(2026, 12, 11))
        servico.reservar("BOLA-001", "Ana", date(2026, 12, 10), date(2026, 12, 11))


if __name__ == "__main__":
    unittest.main()
