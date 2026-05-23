from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app.auth import register as reg_module, login as login_module

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["GET","POST"])
def login_view():
    if session.get("id_usuario"):
        return redirect(url_for("countdown.index"))
    if request.method == "POST":
        r = login_module.iniciar_sesion(
            request.form.get("correo","").strip(),
            request.form.get("contrasena","")
        )
        if r["exito"]:
            flash("¡Bienvenido de vuelta!", "success")
            return redirect(request.args.get("next") or url_for("countdown.index"))
        flash(r["mensaje"], "danger")
    return render_template("login.html")

@auth_bp.route("/register", methods=["GET","POST"])
def register_view():
    if session.get("id_usuario"):
        return redirect(url_for("countdown.index"))
    if request.method == "POST":
        r = reg_module.registrar_usuario(
            request.form.get("nombre","").strip(),
            request.form.get("correo","").strip(),
            request.form.get("contrasena","")
        )
        if r["exito"]:
            flash("¡Cuenta creada! Ahora inicia sesión.", "success")
            return redirect(url_for("auth.login_view"))
        flash(r["mensaje"], "danger")
    return render_template("register.html")

@auth_bp.route("/logout")
def logout_view():
    uid = session.get("id_usuario")
    if uid:
        login_module.cerrar_sesion(uid)
    flash("Sesión cerrada.", "info")
    return redirect(url_for("auth.login_view"))
