"""Módulo emprestimos.

Segredo: esconde como o prazo padrão de devolução e o atraso são calculados (RN01, RN02).
Protege o cenário C03 (modificabilidade).
"""
from locomat.emprestimos.modelo import Emprestimo
from locomat.emprestimos.politicas import PoliticaDePrazo, PrazoPadrao, PrazoPorTipo
from locomat.emprestimos.portas import RepositorioEmprestimos
from locomat.emprestimos.servico import EmprestimoInvalido, EmprestimoService

__all__ = ["Emprestimo", "EmprestimoInvalido", "EmprestimoService", "PoliticaDePrazo",
           "PrazoPadrao", "PrazoPorTipo", "RepositorioEmprestimos"]
