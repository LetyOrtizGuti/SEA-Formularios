from contextlib import closing
from flask_login import UserMixin
from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash


class User(UserMixin):

    def __init__(self, id, name, email, role, approved):
        self.id = id
        self.name = name
        self.email = email
        self.role = role
        self.approved = approved


def crear_usuario(conectar_db, name, email, password):

    email = email.strip().lower()
    password_hash = generate_password_hash(password)

    with closing(conectar_db()) as conexion:
        with conexion.cursor() as cursor:

            cursor.execute("""
                INSERT INTO users
                (name, email, password_hash)
                VALUES (%s, %s, %s)
                ON CONFLICT (email) DO NOTHING
                RETURNING id
            """, (name, email, password_hash))

            result = cursor.fetchone()
            conexion.commit()

    return result is not None


def obtener_usuario(conectar_db, user_id):

    with closing(conectar_db()) as conexion:
        with conexion.cursor() as cursor:

            cursor.execute("""
                SELECT id, name, email, role, approved
                FROM users
                WHERE id = %s
            """, (user_id,))

            row = cursor.fetchone()

    return User(*row) if row else None


def autenticar_usuario(conectar_db, email, password):

    email = email.strip().lower()

    with closing(conectar_db()) as conexion:
        with conexion.cursor() as cursor:

            cursor.execute("""
                SELECT id, name, email, role,
                       approved, password_hash
                FROM users
                WHERE email = %s
            """, (email,))

            row = cursor.fetchone()

    if row and row[4] and check_password_hash(row[5], password):
        return User(*row[:5])

    return None

