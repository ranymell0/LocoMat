"""Módulo manutencao.

Segredo: esconde como o dano e o reparo são registrados e quando o material volta ao estoque (RN05).
"""
from locomat.manutencao.modelo import Reparo
from locomat.manutencao.portas import RepositorioReparos
from locomat.manutencao.servico import ManutencaoInvalida, ManutencaoService

__all__ = ["ManutencaoInvalida", "ManutencaoService", "Reparo", "RepositorioReparos"]
