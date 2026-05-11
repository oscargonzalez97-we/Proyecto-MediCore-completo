from app.config.database import get_connection
from app.schemas.receta_schema import RecetaCreate


def crear_receta(db, receta: RecetaCreate):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        INSERT INTO recetas (id_paciente, id_medico, fecha, descripcion)
        VALUES (%s, %s, %s, %s)
    """

    values = (
        receta.id_paciente,
        receta.id_medico,
        receta.fecha,
        receta.descripcion
    )

    cursor.execute(query, values)
    conn.commit()

    nuevo_id = cursor.lastrowid

    cursor.execute("SELECT * FROM recetas WHERE id_receta = %s", (nuevo_id,))
    nueva_receta = cursor.fetchone()

    cursor.close()
    conn.close()

    return nueva_receta


def obtener_recetas(db):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM recetas")
    recetas = cursor.fetchall()

    cursor.close()
    conn.close()

    return recetas


def obtener_receta(db, id_receta: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM recetas WHERE id_receta = %s", (id_receta,))
    receta = cursor.fetchone()

    cursor.close()
    conn.close()

    return receta


def actualizar_receta(db, id_receta: int, datos: RecetaCreate):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        UPDATE recetas
        SET id_paciente=%s, id_medico=%s, fecha=%s, descripcion=%s
        WHERE id_receta=%s
    """

    values = (
        datos.id_paciente,
        datos.id_medico,
        datos.fecha,
        datos.descripcion,
        id_receta
    )

    cursor.execute(query, values)
    conn.commit()

    cursor.execute("SELECT * FROM recetas WHERE id_receta = %s", (id_receta,))
    receta_actualizada = cursor.fetchone()

    cursor.close()
    conn.close()

    return receta_actualizada


def eliminar_receta(db, id_receta: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM recetas WHERE id_receta = %s", (id_receta,))
    receta = cursor.fetchone()

    if receta:
        cursor.execute("DELETE FROM recetas WHERE id_receta = %s", (id_receta,))
        conn.commit()

    cursor.close()
    conn.close()

    return receta
