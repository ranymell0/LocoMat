from flask import Blueprint, flash, redirect, render_template, request, url_for

from locomat.manutencao import ManutencaoInvalida, ManutencaoService
from locomat.materiais import EstadoMaterial, MaterialInvalido, MaterialService, TransicaoInvalida


def criar_blueprint_manutencao(manutencao: ManutencaoService, materiais: MaterialService) -> Blueprint:
    bp = Blueprint("manutencao", __name__)

    @bp.get("/manutencao")
    def pagina():
        elegiveis = [m for m in materiais.listar() if m.estado != EstadoMaterial.EM_MANUTENCAO]
        return render_template("manutencao.html", reparos=manutencao.listar_em_aberto(),
                               elegiveis=elegiveis)

    @bp.post("/manutencao/dano")
    def registrar_dano():
        try:
            reparo = manutencao.registrar_dano(
                request.form.get("codigo", ""), request.form.get("descricao", ""),
                request.form.get("registrado_por") or "sistema")
            flash(f"Dano registrado: {reparo.material_codigo} foi para a manutenção.", "ok")
        except (ManutencaoInvalida, MaterialInvalido, TransicaoInvalida) as erro:
            flash(str(erro), "erro")
        return redirect(url_for("manutencao.pagina"))

    @bp.post("/manutencao/<codigo>/concluir")
    def concluir_reparo(codigo: str):
        try:
            reparo = manutencao.concluir_reparo(codigo, request.form.get("registrado_por") or "sistema")
            flash(f"Reparo concluído: {reparo.material_codigo} está disponível.", "ok")
        except (ManutencaoInvalida, MaterialInvalido, TransicaoInvalida) as erro:
            flash(str(erro), "erro")
        return redirect(url_for("manutencao.pagina"))

    return bp
