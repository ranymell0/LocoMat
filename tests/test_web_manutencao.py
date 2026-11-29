"""Sistema: H07 e H08 pela tela, de ponta a ponta (tela -> serviços -> repositórios -> banco)."""
import unittest

from locomat import create_app


class ManutencaoPelaWebTest(unittest.TestCase):
    def setUp(self):
        self.cliente = create_app(":memory:").test_client()
        self.cliente.post("/materiais", data={"codigo": "SURDO-01", "nome": "Surdo",
                                              "tipo": "instrumento_bateria", "conservacao": "bom"})

    def html(self, resposta):
        return resposta.get_data(as_text=True)

    def test_registrar_dano_e_concluir_reparo(self):
        resp = self.cliente.post("/manutencao/dano", follow_redirects=True, data={
            "codigo": "SURDO-01", "descricao": "Pele rasgada", "registrado_por": "Weder"})
        html = self.html(resp)
        self.assertIn("Dano registrado: SURDO-01", html)
        self.assertIn("Pele rasgada", html)
        self.assertIn("<td>em manutencao</td>",
                      self.html(self.cliente.get("/materiais?estado=em_manutencao")))

        resp = self.cliente.post("/manutencao/SURDO-01/concluir", follow_redirects=True)
        self.assertIn("Reparo concluído: SURDO-01", self.html(resp))
        self.assertIn("Nenhum reparo em aberto.", self.html(resp))
        historico = self.html(self.cliente.get("/materiais/SURDO-01/historico"))
        self.assertIn("dano", historico)
        self.assertIn("conclusao_manutencao", historico)

    def test_dano_sem_descricao_mostra_mensagem_e_nao_muda_o_material(self):
        resp = self.cliente.post("/manutencao/dano", follow_redirects=True, data={
            "codigo": "SURDO-01", "descricao": "  "})
        self.assertIn("Descreva o dano.", self.html(resp))
        self.assertIn("SURDO-01", self.html(self.cliente.get("/materiais?estado=disponivel")))

    def test_concluir_reparo_de_material_que_nao_esta_em_manutencao(self):
        resp = self.cliente.post("/manutencao/SURDO-01/concluir", follow_redirects=True)
        self.assertIn("Não é possível concluir reparo: o material está disponível.", self.html(resp))


if __name__ == "__main__":
    unittest.main()
