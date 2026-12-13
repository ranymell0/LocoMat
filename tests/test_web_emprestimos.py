"""Sistema: H03 e H04 pela tela, de ponta a ponta (tela -> serviços -> repositórios -> banco)."""
import unittest

from locomat import create_app


class EmprestimoPelaWebTest(unittest.TestCase):
    def setUp(self):
        self.cliente = create_app(":memory:").test_client()
        self.cliente.post("/materiais", data={"codigo": "BOLA-001", "nome": "Bola de vôlei",
                                              "tipo": "esportivo", "conservacao": "bom"})

    def html(self, resposta):
        return resposta.get_data(as_text=True)

    def test_emprestar_aparece_em_aberto_e_devolver_libera(self):
        resp = self.cliente.post("/emprestimos", follow_redirects=True, data={
            "codigo": "BOLA-001", "responsavel": "Ana", "registrado_por": "Marco"})
        html = self.html(resp)
        self.assertIn("Empréstimo registrado: BOLA-001 para Ana", html)
        self.assertIn("no prazo", html)
        self.assertIn("<td>emprestado</td>", self.html(self.cliente.get("/materiais?estado=emprestado")))

        resp = self.cliente.post("/emprestimos/BOLA-001/devolver", follow_redirects=True)
        html = self.html(resp)
        self.assertIn("Devolução registrada: BOLA-001.", html)
        self.assertIn("Nenhum empréstimo em aberto.", html)
        historico = self.html(self.cliente.get("/materiais/BOLA-001/historico"))
        self.assertIn("emprestimo", historico)
        self.assertIn("devolucao", historico)

    def test_emprestimo_sem_responsavel_mostra_mensagem(self):
        resp = self.cliente.post("/emprestimos", follow_redirects=True,
                                 data={"codigo": "BOLA-001", "responsavel": "  "})
        self.assertIn("Informe o responsável pelo empréstimo.", self.html(resp))

    def test_material_ja_emprestado_nao_pode_ser_emprestado_de_novo(self):
        self.cliente.post("/emprestimos", data={"codigo": "BOLA-001", "responsavel": "Ana"})
        resp = self.cliente.post("/emprestimos", follow_redirects=True,
                                 data={"codigo": "BOLA-001", "responsavel": "Beto"})
        self.assertIn("Não é possível emprestar: o material está emprestado.", self.html(resp))

    def test_devolver_sem_emprestimo_em_aberto(self):
        resp = self.cliente.post("/emprestimos/BOLA-001/devolver", follow_redirects=True)
        self.assertIn("Não há empréstimo em aberto para BOLA-001.", self.html(resp))

    def test_pagina_de_atrasos_vazia_e_responsavel_nao_autorizado(self):
        html = self.html(self.cliente.get("/emprestimos/atrasos"))
        self.assertIn("Nenhum empréstimo em atraso.", html)
        resp = self.cliente.post("/emprestimos", follow_redirects=True,
                                 data={"codigo": "BOLA-001", "responsavel": "Intruso"})
        self.assertIn("não está autorizado", self.html(resp))


if __name__ == "__main__":
    unittest.main()

