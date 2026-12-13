"""Módulo reservas.

Segredo: esconde como se detecta e se impede a sobreposição de reservas (RN04).
Protege o cenário C02 (integridade das reservas).
"""
from locomat.reservas.modelo import Reserva
from locomat.reservas.portas import RepositorioReservas
from locomat.reservas.regras import LIMITE_RESERVAS_ATIVAS_POR_PESSOA, sobrepoe
from locomat.reservas.servico import ReservaConflitante, ReservaInvalida, ReservaService

__all__ = ["LIMITE_RESERVAS_ATIVAS_POR_PESSOA", "Reserva", "ReservaConflitante",
           "ReservaInvalida", "ReservaService", "RepositorioReservas", "sobrepoe"]
