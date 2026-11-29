"""Padrão Repository (Weder): o mesmo contrato para o fake em memória e para o SQL."""
import unittest

from locomat.persistencia import Banco, RepositorioReservasSQL
from tests.contrato_reservas import ContratoRepositorioReservas
from tests.dubles import RepositorioReservasEmMemoria


class RepositorioReservasEmMemoriaTest(ContratoRepositorioReservas, unittest.TestCase):
    def criar_repositorio(self):
        return RepositorioReservasEmMemoria()


class RepositorioReservasSQLTest(ContratoRepositorioReservas, unittest.TestCase):
    def criar_repositorio(self):
        banco = Banco(":memory:")
        banco.criar_esquema()
        return RepositorioReservasSQL(banco)


if __name__ == "__main__":
    unittest.main()
