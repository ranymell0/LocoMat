from flask import Blueprint, flash, redirect, render_template, request, url_for

from locomat.emprestimos import EmprestimoInvalido, EmprestimoService
from locomat.materiais import EstadoMaterial, MaterialInvalido, MaterialService, TransicaoInvalida


def criar_blueprint_emprestimos(emprestimos: EmprestimoService, materiais: MaterialService) -> Blueprint:
    bp = Blueprint("emprestimos", __name__)

    @bp.get("/emprestimos")
    def pagina():
        linhas = [(e, emprestimos.dias_de_atraso(e)) for e in emprestimos.listar_ativos()]
        return render_template("emprestimos.html", linhas=linhas,
                               disponiveis=materiais.listar(estado=EstadoMaterial.DISPONIVEL.value))

    @bp.get("/emprestimos/atrasos")
    def atrasos():
        return render_template("atrasos.html", grupos=emprestimos.atrasados_por_responsavel())

    @bp.post("/emprestimos")
    def emprestar():
        try:
            e = emprestimos.emprestar(request.form.get("codigo", ""), request.form.get("responsavel"),
                                      request.form.get("registrado_por") or "sistema")
            flash(f"Empréstimo registrado: {e.material_codigo} para {e.responsavel}, "
                  f"devolver até {e.prazo.strftime('%d/%m/%Y')}.", "ok")
        except (EmprestimoInvalido, MaterialInvalido, TransicaoInvalida) as erro:
            flash(str(erro), "erro")
        return redirect(url_for("emprestimos.pagina"))

    @bp.post("/emprestimos/<codigo>/devolver")
    def devolver(codigo: str):
        try:
            e = emprestimos.devolver(codigo, request.form.get("registrado_por") or "sistema")
            atraso = emprestimos.dias_de_atraso(e)
            aviso = f" com {atraso} dia(s) de atraso" if atraso else ""
            flash(f"Devolução registrada: {e.material_codigo}{aviso}.", "ok")
        except (EmprestimoInvalido, MaterialInvalido, TransicaoInvalida) as erro:
            flash(str(erro), "erro")
        return redirect(url_for("emprestimos.pagina"))

    return bp
