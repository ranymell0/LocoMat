"""Contrato da porta RepositorioReservas (padrão Repository).

Toda implementação (fake em memória e SQL) deve passar nestes mesmos testes; é isso que permite
testar o serviço com o fake e confiar que o SQL se comporta igual. Não é um TestCase: cada
implementação o combina com unittest.TestCase em tests/test_repositorio_reservas.py.
"""
from datetime import date

from locomat.reservas import Reserva


def dia(n: int) -> date:
    return date(2026, 12, n)


def reserva(codigo="BOLA-001", responsavel="Ana", inicio=10, fim=12, por="Weder") -> Reserva:
    return Reserva(codigo, responsavel, dia(inicio), dia(fim), por)


class ContratoRepositorioReservas:
    def criar_repositorio(self):
        raise NotImplementedError

    def setUp(self):
        self.repo = self.criar_repositorio()

    def test_adicionar_atribui_id_e_preserva_os_campos(self):
        gravada = self.repo.adicionar(reserva())
        self.assertIsNotNone(gravada.id)
        self.assertEqual((gravada.material_codigo, gravada.responsavel, gravada.inicio, gravada.fim,
                          gravada.registrado_por, gravada.cancelada),
                         ("BOLA-001", "Ana", dia(10), dia(12), "Weder", False))

    def test_buscar_devolve_a_reserva_ou_none(self):
        gravada = self.repo.adicionar(reserva())
        self.assertEqual(self.repo.buscar(gravada.id), gravada)
        self.assertIsNone(self.repo.buscar(999))

    def test_listar_ativas_por_material_filtra_e_ordena_pelo_inicio(self):
        self.repo.adicionar(reserva(inicio=20, fim=22))
        self.repo.adicionar(reserva(inicio=10, fim=12))
        self.repo.adicionar(reserva(codigo="SURDO-01", inicio=11, fim=11))
        datas = [(r.inicio, r.fim) for r in self.repo.listar_ativas_por_material("BOLA-001")]
        self.assertEqual(datas, [(dia(10), dia(12)), (dia(20), dia(22))])

    def test_cancelar_tira_das_ativas_mas_mantem_o_registro(self):
        gravada = self.repo.adicionar(reserva())
        cancelada = self.repo.cancelar(gravada.id)
        self.assertTrue(cancelada.cancelada)
        self.assertEqual(self.repo.listar_ativas_por_material("BOLA-001"), [])
        self.assertTrue(self.repo.buscar(gravada.id).cancelada)

    def test_cancelar_reserva_inexistente_levanta_key_error(self):
        with self.assertRaises(KeyError):
            self.repo.cancelar(999)

    def test_listar_ativas_traz_todos_os_materiais_pelo_inicio(self):
        self.repo.adicionar(reserva(codigo="SURDO-01", inicio=15, fim=16))
        self.repo.adicionar(reserva(codigo="BOLA-001", inicio=10, fim=11))
        cancelada = self.repo.adicionar(reserva(codigo="BOLA-001", inicio=12, fim=13))
        self.repo.cancelar(cancelada.id)
        self.assertEqual([r.material_codigo for r in self.repo.listar_ativas()],
                         ["BOLA-001", "SURDO-01"])

    def test_contar_ativas_por_responsavel(self):
        self.repo.adicionar(reserva(responsavel="Ana", inicio=10, fim=11))
        self.repo.adicionar(reserva(codigo="SURDO-01", responsavel="Ana", inicio=12, fim=13))
        self.repo.adicionar(reserva(responsavel="Beto", inicio=14, fim=15))
        cancelada = self.repo.adicionar(reserva(codigo="SURDO-01", responsavel="Ana",
                                                inicio=16, fim=17))
        self.repo.cancelar(cancelada.id)
        self.assertEqual(self.repo.contar_ativas_por_responsavel("Ana"), 2)
        self.assertEqual(self.repo.contar_ativas_por_responsavel("ana"), 2)
        self.assertEqual(self.repo.contar_ativas_por_responsavel("Beto"), 1)
        self.assertEqual(self.repo.contar_ativas_por_responsavel("Caio"), 0)
