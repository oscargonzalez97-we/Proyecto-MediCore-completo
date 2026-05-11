from app.config.database import get_connection
from app.schemas.medico_schema import MedicoCreate


def crear_medico(db, medico: MedicoCreate):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        INSERT INTO medicos (nombre, especialidad, telefono, correo)
        VALUES (%s, %s, %s, %s)
    """

    values = (
        medico.nombre,
        medico.especialidad,
        medico.telefono,
        medico.correo
    )

    cursor.execute(query, values)
    conn.commit()

    nuevo_id = cursor.lastrowid

    cursor.execute("SELECT * FROM medicos WHERE id_medico = %s", (nuevo_id,))
    nuevo_medico = cursor.fetchone()

    cursor.close()
    conn.close()

    return nuevo_medico


def obtener_medicos(db):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM medicos")
    medicos = cursor.fetchall()

    cursor.close()
    conn.close()

    return medicos


def obtener_medico(db, id_medico: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM medicos WHERE id_medico = %s", (id_medico,))
    medico = cursor.fetchone()

    cursor.close()
    conn.close()

    return medico


def actualizar_medico(db, id_medico: int, datos: MedicoCreate):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        UPDATE medicos
        SET nombre=%s, especialidad=%s, telefono=%s, correo=%s
        WHERE id_medico=%s
    """

    values = (
        datos.nombre,
        datos.especialidad,
        datos.telefono,
        datos.correo,
        id_medico
    )

    cursor.execute(query, values)
    conn.commit()

    cursor.execute("SELECT * FROM medicos WHERE id_medico = %s", (id_medico,))
    medico_actualizado = cursor.fetchone()

    cursor.close()
    conn.close()

    return medico_actualizado


def eliminar_medico(db, id_medico: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM medicos WHERE id_medico = %s", (id_medico,))
    medico = cursor.fetchone()

    if medico:
        cursor.execute("DELETE FROM medicos WHERE id_medico = %s", (id_medico,))
        conn.commit()

    cursor.close()
    conn.close()

    return medico
