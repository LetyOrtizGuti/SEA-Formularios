from flask import Flask, render_template, request, jsonify
import psycopg2
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

DEBUG_MODE = os.getenv("FLASK_DEBUG", "false").lower() == "true"


# CONEXIÓN CON POSTGRESQL

def conectar_db():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port=os.getenv("DB_PORT")
    )


# PÁGINA PRINCIPAL

@app.route("/")
def home():
    return render_template("index.html")


# HEALTH CHECK

@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200


# SOLICITUD INDIVIDUAL

@app.route("/individual", methods=["GET", "POST"])
def individual():

    if request.method == "POST":

        searchable = request.form.get("searchable") == "true"
        share_contact = searchable and request.form.get("share_contact") == "true"

        name = request.form["name"]
        email = request.form["email"]
        university = request.form["university"] 
        degree = request.form["degree"]
        linkedin = request.form.get("linkedin", "") or None
        motivation = request.form["motivation"]

        conexion = conectar_db()
        cursor = conexion.cursor()

        cursor.execute("""
            INSERT INTO individual_applications
            (name, email, university, degree, linkedin, motivation, searchable, share_contact)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (name, email, university, degree, linkedin, motivation, searchable, share_contact))

        conexion.commit()

        cursor.close()
        conexion.close()

        return render_template("confirmacion_individual.html",
            name=name, email=email, university=university,
            degree=degree, linkedin=linkedin, motivation=motivation
        )

    return render_template("individual.html")


# SOLICITUD DE CLUB

@app.route("/club", methods=["GET", "POST"])
def club():

    if request.method == "POST":

        searchable = request.form.get("searchable") == "true"
        share_contact = searchable and request.form.get("share_contact") == "true"

        club_name = request.form["club_name"]
        university = request.form["university"]
        description = request.form["description"]
        members = int(request.form["members"])
        club_website = request.form.get("club_website", "") or None
        president = request.form["president"]
        email = request.form["email"]
        linkedin = request.form.get("linkedin", "") or None

        conexion = conectar_db()
        cursor = conexion.cursor()

        cursor.execute("""
            INSERT INTO club_applications
            (club_name, university, description, members,
             club_website, president, email, linkedin, searchable, share_contact)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (club_name, university, description, members,
              club_website, president, email, linkedin, searchable, share_contact))

        conexion.commit()

        cursor.close()
        conexion.close()

        return render_template("confirmacion_club.html",
            club_name=club_name, university=university,
            president=president, email=email
        )

    return render_template("club.html")



# SEA INTELLIGENCE

from intelligence import buscar_perfiles
from database import obtener_perfiles

@app.route("/intelligence", methods=["GET", "POST"])
def intelligence():

    query = ""
    profile_type = "Todos"
    results = []

    if request.method == "POST":

        query = request.form.get("query", "").strip()[:500]
        profile_type = request.form.get("profile_type", "Todos")

        if profile_type not in ["Todos", "Estudiante", "Club"]:
            profile_type = "Todos"

        profiles = obtener_perfiles(
            conectar_db,
            contacto_permitido=bool(
                current_user.is_authenticated
                and current_user.approved
            )
        )

        results = buscar_perfiles(
            query,
            profiles,
            profile_type
        )

    return render_template(
        "intelligence.html",
        query=query,
        profile_type=profile_type,
        results=results
    )




from flask_login import LoginManager, current_user
from flask_wtf.csrf import CSRFProtect
from auth import obtener_usuario
from auth_routes import auth_bp

app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

csrf = CSRFProtect(app)

login_manager = LoginManager(app)
login_manager.login_view = "auth.login"

@login_manager.user_loader
def load_user(user_id):
    user = obtener_usuario(conectar_db, user_id)
    return user if user and user.approved else None

app.register_blueprint(auth_bp)

from admin_routes import admin_bp
app.register_blueprint(admin_bp)



if __name__ == "__main__":
    app.run(debug=DEBUG_MODE, port=5001)