from flask import Blueprint, render_template, request
from flask import redirect, url_for, session
from flask_login import login_user, logout_user, login_required
from auth import crear_usuario, autenticar_usuario

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    error = ""
    success = False

    if request.method == "POST":

        from app import conectar_db

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not name or not email or "@" not in email:
            error = "Introduce un nombre y un email válido."

        elif len(name) > 150 or len(email) > 150:
            error = "Los datos son demasiado largos."

        elif len(password) < 8 or len(password) > 128:
            error = "La contraseña debe tener entre 8 y 128 caracteres."

        else:
            success = crear_usuario(
                conectar_db, name, email, password
            )

            if not success:
                error = "No se ha podido crear la cuenta."

    return render_template(
        "register.html", error=error, success=success
    )


@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    error = ""

    if request.method == "POST":

        from app import conectar_db

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user = autenticar_usuario(
            conectar_db, email, password
        ) if len(password) <= 128 else None

        if user:
            session.clear()
            login_user(user)
            return redirect(url_for("intelligence"))

        error = "Credenciales incorrectas o cuenta pendiente de aprobación."

    return render_template("login.html", error=error)


@auth_bp.route("/logout", methods=["POST"])
@login_required
def logout():

    logout_user()
    session.clear()

    return redirect(url_for("auth.login"))

