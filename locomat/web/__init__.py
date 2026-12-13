"""Módulo web.

Segredo: esconde o framework web (Flask) e como as telas são montadas.
Só conversa com os serviços dos módulos de domínio.
"""
from locomat.web.rotas import criar_blueprint
from locomat.web.rotas_acesso import criar_blueprint_acesso
from locomat.web.rotas_emprestimos import criar_blueprint_emprestimos
from locomat.web.rotas_manutencao import criar_blueprint_manutencao
from locomat.web.rotas_reservas import criar_blueprint_reservas

__all__ = ["criar_blueprint", "criar_blueprint_acesso", "criar_blueprint_emprestimos",
           "criar_blueprint_manutencao", "criar_blueprint_reservas"]
