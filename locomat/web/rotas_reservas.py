from datetime import date

from flask import Blueprint, flash, redirect, render_template, request, url_for

from locomat.materiais import MaterialInvalido, MaterialService
from locomat.reservas import ReservaInvalida, ReservaService


def criar_blueprint_reservas(reservas: ReservaService, materiais: MaterialService) -> Blueprint:
    bp = Blueprint("reservas", __name__)

    @bp.get("/reservas")
    def pagina():
        return render_template("reservas.html", reservas=reservas.listar_ativas(),
                               materiais=materiais.listar())

    @bp.post("/reservas")
    def reservar():
        try:
            inicio = date.fromisoformat(request.form.get("inicio", ""))
            fim = date.fromisoformat(request.form.get("fim", ""))
        except ValueError:
            flash("Informe a data inicial e a data final.", "erro")
            return redirect(url_for("reservas.pagina"))
        try:
            r = reservas.reservar(request.form.get("codigo", ""), request.form.get("responsavel"),
                                  inicio, fim, request.form.get("registrado_por") or "sistema")
            flash(f"Reserva registrada: {r.material_codigo} para {r.responsavel}, "
                  f"de {r.inicio.strftime('%d/%m/%Y')} a {r.fim.strftime('%d/%m/%Y')}.", "ok")
        except (ReservaInvalida, MaterialInvalido) as erro:  # inclui ReservaConflitante
            flash(str(erro), "erro")
        return redirect(url_for("reservas.pagina"))

    @bp.post("/reservas/<int:reserva_id>/cancelar")
    def cancelar(reserva_id: int):
        try:
            r = reservas.cancelar(reserva_id, request.form.get("registrado_por") or "sistema")
            flash(f"Reserva cancelada: {r.material_codigo} de {r.responsavel}.", "ok")
        except (ReservaInvalida, MaterialInvalido) as erro:
            flash(str(erro), "erro")
        return redirect(url_for("reservas.pagina"))

    return bp
