"""Sistema: tela de responsáveis autorizados (RN06)."""
import unittest

from locomat import create_app


class AcessoPelaWebTest(unittest.TestCase):
    def setUp(self):
        self.cliente = create_app(":memory:").test_client()

    def test_lista_iniciais_e_cadastra_novo(self):
        html = self.cliente.get("/acesso").get_data(as_text=True)
        self.assertIn("ana", html)
        resp = self.cliente.post("/acesso", follow_redirects=True, data={"nome": "Diana"})
        self.assertIn("Responsável autorizado: diana.", resp.get_data(as_text=True))
        self.assertIn("diana", resp.get_data(as_text=True))


if __name__ == "__main__":
    unittest.main()
