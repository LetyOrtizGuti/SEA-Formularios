from contextlib import closing


def obtener_perfiles(conectar_db, contacto_permitido=False):

    profiles = []

    with closing(conectar_db()) as conexion:
        with conexion.cursor() as cursor:

            cursor.execute("""
                SELECT name, university, degree, motivation,
                       share_contact, email, linkedin
                FROM individual_applications
                WHERE searchable = TRUE
            """)

            for row in cursor.fetchall():

                allowed = row[4] and contacto_permitido

                profiles.append({
                    "name": row[0],
                    "type": "Estudiante",
                    "university": row[1] or "",
                    "degree": row[2] or "",
                    "description": row[3] or "",
                    "email": (row[5] or "") if allowed else "",
                    "linkedin": (row[6] or "") if allowed else ""
                })

            cursor.execute("""
                SELECT club_name, university, description,
                       share_contact, email, linkedin
                FROM club_applications
                WHERE searchable = TRUE
            """)

            for row in cursor.fetchall():

                allowed = row[3] and contacto_permitido

                profiles.append({
                    "name": row[0],
                    "type": "Club",
                    "university": row[1] or "",
                    "degree": "Asociación universitaria",
                    "description": row[2] or "",
                    "email": (row[4] or "") if allowed else "",
                    "linkedin": (row[5] or "") if allowed else ""
                })

    return profiles
