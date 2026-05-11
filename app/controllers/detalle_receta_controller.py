from app.config.database import get_connection
from app.schemas.detalle_receta_schema import DetalleRecetaCreate


def crear_detalle(db, detalle: DetalleRecetaCreate):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        INSERT INTO detalle_receta (id_receta, id_medicamento, indicaciones)
        VALUES (%s, %s, %s)
    """

    values = (
        detalle.id_receta,
        detalle.id_medicamento,
        detalle.indicaciones
    )

    cursor.execute(query, values)
    conn.commit()

    nuevo_id = cursor.lastrowid

    cursor.execute("SELECT * FROM detalle_receta WHERE id_detalle = %s", (nuevo_id,))
    nuevo_detalle = cursor.fetchone()

    cursor.close()
    conn.close()

    return nuevo_detalle


def obtener_detalles(db):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM detalle_receta")
    detalles = cursor.fetchall()

    cursor.close()
    conn.close()

    return detalles


def obtener_detalle(db, id_detalle: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM detalle_receta WHERE id_detalle = %s", (id_detalle,))
    detalle = cursor.fetchone()

    cursor.close()
    conn.close()

    return detalle


def actualizar_detalle(db, id_detalle: int, datos: DetalleRecetaCreate):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        UPDATE detalle_receta
        SET id_receta=%s, id_medicamento=%s, indicaciones=%s
        WHERE id_detalle=%s
    """

    values = (
        datos.id_receta,
        datos.id_medicamento,
        datos.indicaciones,
        id_detalle
    )

    cursor.execute(query, values)
    conn.commit()

    cursor.execute("SELECT * FROM detalle_receta WHERE id_detalle = %s", (id_detalle,))
    detalle_actualizado = cursor.fetchone()

    cursor.close()
    conn.close()

    return detalle_actualizado


def eliminar_detalle(db, id_detalle: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM detalle_receta WHERE id_detalle = %s", (id_detalle,))
    detalle = cursor.fetchone()

    if detalle:
        cursor.execute("DELETE FROM detalle_receta WHERE id_detalle = %s", (id_detalle,))
        conn.commit()

    cursor.close()
    conn.close()

    return detalle
