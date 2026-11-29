"""LocoMat: controle de empréstimo, reserva e manutenção de materiais da Atlética Loucomotiva.

Este arquivo é a raiz de composição: o único lugar que conhece, ao mesmo tempo,
a interface web, os módulos de domínio e a persistência concreta.
"""
import os
from datetime import datetime, timezone

from flask import Flask

from locomat.historico import HistoricoService
from locomat.manutencao import ManutencaoService
from locomat.materiais import MaterialService
from locomat.persistencia import (
    Banco,
    RepositorioHistoricoSQL,
    RepositorioMateriaisSQL,
    RepositorioReparosSQL,
)
from locomat.web import criar_blueprint, criar_blueprint_manutencao


def create_app(caminho_banco: str | None = None) -> Flask:
    caminho = caminho_banco or os.environ.get("LOCOMAT_DB", "locomat.db")
    banco = Banco(caminho)
    banco.criar_esquema()

    historico = HistoricoService(RepositorioHistoricoSQL(banco))
    materiais = MaterialService(RepositorioMateriaisSQL(banco), historico, banco.transacao)
    manutencao = ManutencaoService(materiais, RepositorioReparosSQL(banco), banco.transacao,
                                   lambda: datetime.now(timezone.utc))

    app = Flask(__name__, template_folder="web/templates")
    app.config["SECRET_KEY"] = os.environ.get("LOCOMAT_SECRET", "dev-apenas-para-desenvolvimento")
    app.register_blueprint(criar_blueprint(materiais, historico))
    app.register_blueprint(criar_blueprint_manutencao(manutencao, materiais))
    app.extensions["locomat_banco"] = banco
    return app
