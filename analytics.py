import pandas as pd
from contextlib import closing


def obtener_analytics(conectar_db):
    with closing(conectar_db()) as conexion:
        with conexion.cursor() as cursor:
            cursor.execute("SELECT university, degree, created_at, searchable FROM individual_applications")
            students = pd.DataFrame(cursor.fetchall(), columns=["university", "degree", "created_at", "searchable"])
            cursor.execute("SELECT university, created_at, searchable FROM club_applications")
            clubs = pd.DataFrame(cursor.fetchall(), columns=["university", "created_at", "searchable"])
    universities = pd.concat([students["university"], clubs["university"]]).dropna().astype(str).str.strip()
    universities = universities[universities != ""]
    stats = {"students": len(students), "clubs": len(clubs), "universities": int(universities.nunique()), "visible_profiles": int(students["searchable"].sum() + clubs["searchable"].sum()), "total_applications": len(students) + len(clubs)}
    ranking = universities.value_counts().head(10)
    degrees = students["degree"].dropna().astype(str).str.strip()
    degrees = degrees[degrees != ""].value_counts().head(10)
    dates = pd.to_datetime(pd.concat([students["created_at"], clubs["created_at"]]), errors="coerce").dropna()
    evolution = dates.dt.strftime("%Y-%m").value_counts().sort_index()
    return {"stats": stats, "universities": {"labels": ranking.index.tolist(), "values": ranking.tolist()}, "degrees": {"labels": degrees.index.tolist(), "values": degrees.tolist()}, "evolution": {"labels": evolution.index.tolist(), "values": evolution.tolist()}}
