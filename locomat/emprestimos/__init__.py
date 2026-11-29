"""Módulo emprestimos.

Segredo: esconde como o prazo padrão de devolução e o atraso são calculados (RN01, RN02).
Protege o cenário C03 (modificabilidade).
"""
from locomat.emprestimos.politicas import PoliticaDePrazo, PrazoPadrao

__all__ = ["PoliticaDePrazo", "PrazoPadrao"]
