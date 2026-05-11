from app.config.database import get_connection
from app.schemas.historial_schema import HistorialCreate


def crear_historial(db, historial: HistorialCreate):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        INSERT INTO historial_clinico (id_paciente, diagnostico, tratamiento, fecha)
        VALUES (%s, %s, %s, %s)
    """

    values = (
        historial.id_paciente,
        historial.diagnostico,
        historial.tratamiento,
        historial.fecha
    )

    cursor.execute(query, values)
    conn.commit()

    nuevo_id = cursor.lastrowid

    cursor.execute("SELECT * FROM historial_clinico WHERE id_historial = %s", (nuevo_id,))
    nuevo_historial = cursor.fetchone()

    cursor.close()
    conn.close()

    return nuevo_historial


def obtener_historiales(db):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM historial_clinico")
    historiales = cursor.fetchall()

    cursor.close()
    conn.close()

    return historiales


def obtener_historial(db, id_historial: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM historial_clinico WHERE id_historial = %s", (id_historial,))
    historial = cursor.fetchone()

    cursor.close()
    conn.close()

    return historial


def actualizar_historial(db, id_historial: int, datos: HistorialCreate):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        UPDATE historial_clinico
        SET id_paciente=%s, diagnostico=%s, tratamiento=%s, fecha=%s
        WHERE id_historial=%s
    """

    values = (
        datos.id_paciente,
        datos.diagnostico,
        datos.tratamiento,
        datos.fecha,
        id_historial
    )

    cursor.execute(query, values)
    conn.commit()

    cursor.execute("SELECT * FROM historial_clinico WHERE id_historial = %s", (id_historial,))
    historial_actualizado = cursor.fetchone()

    cursor.close()
    conn.close()

    return historial_actualizado


def eliminar_historial(db, id_historial: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM historial_clinico WHERE id_historial = %s", (id_historial,))
    historial = cursor.fetchone()

    if historial:
        cursor.execute("DELETE FROM historial_clinico WHERE id_historial = %s", (id_historial,))
        conn.commit()

    cursor.close()
    conn.close()

    return historial
