from flask import Blueprint, flash, redirect, render_template, request, url_for

from locomat.acesso import AcessoNegado, CadastroAcesso


def criar_blueprint_acesso(acesso: CadastroAcesso) -> Blueprint:
    bp = Blueprint("acesso", __name__)

    @bp.get("/acesso")
    def pagina():
        return render_template("acesso.html", nomes=acesso.listar())

    @bp.post("/acesso")
    def cadastrar():
        try:
            nome = acesso.cadastrar(request.form.get("nome", ""))
            flash(f"Responsável autorizado: {nome}.", "ok")
        except AcessoNegado as erro:
            flash(str(erro), "erro")
        return redirect(url_for("acesso.pagina"))

    return bp
