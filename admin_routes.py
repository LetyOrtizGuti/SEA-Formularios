from contextlib import closing
from functools import wraps
from flask import Blueprint, render_template, request
from flask import redirect, url_for, abort
from flask_login import current_user, login_required

admin_bp = Blueprint("admin", __name__)


def admin_required(func):

    @wraps(func)
    @login_required
    def decorated(*args, **kwargs):

        if not current_user.approved:
            abort(403)

        if current_user.role != "admin":
            abort(403)

        return func(*args, **kwargs)

    return decorated


@admin_bp.route("/admin")
@admin_required
def dashboard():

    from app import conectar_db

    with closing(conectar_db()) as conexion:
        with conexion.cursor() as cursor:

            cursor.execute("""
                SELECT id, name, email, role,
                       approved, created_at
                FROM users
                ORDER BY approved ASC, created_at DESC
            """)

            users = cursor.fetchall()

    stats = {
        "total": len(users),
        "pending": sum(not u[4] for u in users),
        "approved": sum(bool(u[4]) for u in users),
        "admins": sum(u[3] == "admin" and u[4] for u in users)
    }

    return render_template(
        "admin.html",
        users=users,
        stats=stats
    )


@admin_bp.route("/admin/users/<int:user_id>", methods=["POST"])
@admin_required
def update_user(user_id):

    from app import conectar_db

    action = request.form.get("action")

    if action not in ["approve", "revoke"]:
        abort(400)

    if user_id == current_user.id:
        abort(403)

    approved = action == "approve"

    with closing(conectar_db()) as conexion:
        with conexion.cursor() as cursor:

            cursor.execute("""
                UPDATE users
                SET approved = %s
                WHERE id = %s
                AND role = 'member'
            """, (approved, user_id))

            conexion.commit()

    return redirect(url_for("admin.dashboard"))



@admin_bp.route("/admin/analytics")
@admin_required
def analytics_dashboard():
    from app import conectar_db
    from analytics import obtener_analytics
    return render_template("analytics.html", data=obtener_analytics(conectar_db))
