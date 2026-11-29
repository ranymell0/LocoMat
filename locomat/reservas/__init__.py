"""Módulo reservas.

Segredo: esconde como se detecta e se impede a sobreposição de reservas (RN04).
Protege o cenário C02 (integridade das reservas).
"""
from locomat.reservas.modelo import Reserva
from locomat.reservas.portas import RepositorioReservas
from locomat.reservas.regras import sobrepoe

__all__ = ["Reserva", "RepositorioReservas", "sobrepoe"]
