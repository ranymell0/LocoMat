"""Sistema: H05 e H06 pela tela, de ponta a ponta (tela -> serviços -> repositórios -> banco)."""
import unittest

from locomat import create_app


class ReservaPelaWebTest(unittest.TestCase):
    def setUp(self):
        self.cliente = create_app(":memory:").test_client()
        self.cliente.post("/materiais", data={"codigo": "BOLA-001", "nome": "Bola de vôlei",
                                              "tipo": "esportivo", "conservacao": "bom"})

    def html(self, resposta):
        return resposta.get_data(as_text=True)

    def reservar(self, responsavel, inicio, fim):
        return self.cliente.post("/reservas", follow_redirects=True, data={
            "codigo": "BOLA-001", "responsavel": responsavel, "inicio": inicio, "fim": fim})

    def test_reservar_listar_e_cancelar(self):
        html = self.html(self.reservar("Ana", "2026-12-10", "2026-12-15"))
        self.assertIn("Reserva registrada: BOLA-001 para Ana, de 10/12/2026 a 15/12/2026.", html)
        self.assertIn("<td>15/12/2026</td>", html)

        html = self.html(self.cliente.post("/reservas/1/cancelar", follow_redirects=True))
        self.assertIn("Reserva cancelada: BOLA-001 de Ana.", html)
        self.assertIn("Nenhuma reserva ativa.", html)
        self.assertIn("cancelamento_reserva", self.html(self.cliente.get("/materiais/BOLA-001/historico")))

    def test_periodo_sobreposto_mostra_quem_ja_reservou(self):
        self.reservar("Ana", "2026-12-10", "2026-12-15")
        html = self.html(self.reservar("Beto", "2026-12-15", "2026-12-18"))
        self.assertIn("BOLA-001 já está reservado por Ana de 10/12/2026 a 15/12/2026.", html)
        self.assertNotIn("Beto</td>", html)

    def test_periodo_adjacente_e_aceito(self):
        self.reservar("Ana", "2026-12-10", "2026-12-15")
        html = self.html(self.reservar("Beto", "2026-12-16", "2026-12-18"))
        self.assertIn("Reserva registrada: BOLA-001 para Beto", html)

    def test_datas_invalidas_e_fim_antes_do_inicio(self):
        self.assertIn("Informe a data inicial e a data final.", self.html(self.reservar("Ana", "", "")))
        html = self.html(self.reservar("Ana", "2026-12-15", "2026-12-10"))
        self.assertIn("A data final não pode ser anterior à data inicial.", html)

    def test_cancelar_reserva_inexistente(self):
        resp = self.cliente.post("/reservas/99/cancelar", follow_redirects=True)
        self.assertIn("Reserva não encontrada.", self.html(resp))


if __name__ == "__main__":
    unittest.main()
