from flask import Flask, render_template, request
import psycopg2
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)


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


# SOLICITUD INDIVIDUAL

@app.route("/individual", methods=["GET", "POST"])
def individual():

    if request.method == "POST":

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
            (name, email, university, degree, linkedin, motivation)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (name, email, university, degree, linkedin, motivation))

        conexion.commit()

        cursor.close()
        conexion.close()

        return f"""
        <h1>Solicitud recibida</h1>
        <p>Nombre: {name}</p>
        <p>Email: {email}</p>
        <p>Universidad: {university}</p>
        <p>Grado: {degree}</p>
        <p>LinkedIn: {linkedin}</p>
        <p>Motivación: {motivation}</p>
        <a href="/">Volver a SEA</a>
        """

    return render_template("individual.html")


# SOLICITUD DE CLUB

@app.route("/club", methods=["GET", "POST"])
def club():

    if request.method == "POST":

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
             club_website, president, email, linkedin)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (club_name, university, description, members,
              club_website, president, email, linkedin))

        conexion.commit()

        cursor.close()
        conexion.close()

        return f"""
        <h1>Solicitud de club recibida</h1>
        <p>Club: {club_name}</p>
        <p>Universidad: {university}</p>
        <p>Presidente: {president}</p>
        <p>Email: {email}</p>
        <a href="/">Volver a SEA</a>
        """

    return render_template("club.html")


if __name__ == "__main__":
    app.run(debug=True)