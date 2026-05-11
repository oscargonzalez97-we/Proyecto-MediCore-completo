from app.config.database import get_connection
from app.schemas.paciente_schema import PacienteCreate


def crear_paciente(db, paciente: PacienteCreate):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        INSERT INTO pacientes (nombre, apellido, fecha_nacimiento, telefono, correo)
        VALUES (%s, %s, %s, %s, %s)
    """

    values = (
        paciente.nombre,
        paciente.apellido,
        paciente.fecha_nacimiento,
        paciente.telefono,
        paciente.correo
    )

    cursor.execute(query, values)
    conn.commit()

    nuevo_id = cursor.lastrowid

    cursor.execute("SELECT * FROM pacientes WHERE id_paciente = %s", (nuevo_id,))
    nuevo_paciente = cursor.fetchone()

    cursor.close()
    conn.close()

    return nuevo_paciente


def obtener_pacientes(db):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM pacientes")
    pacientes = cursor.fetchall()

    cursor.close()
    conn.close()

    return pacientes


def obtener_paciente(db, id_paciente: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM pacientes WHERE id_paciente = %s", (id_paciente,))
    paciente = cursor.fetchone()

    cursor.close()
    conn.close()

    return paciente


def actualizar_paciente(db, id_paciente: int, datos: PacienteCreate):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        UPDATE pacientes
        SET nombre=%s, apellido=%s, fecha_nacimiento=%s, telefono=%s, correo=%s
        WHERE id_paciente=%s
    """

    values = (
        datos.nombre,
        datos.apellido,
        datos.fecha_nacimiento,
        datos.telefono,
        datos.correo,
        id_paciente
    )

    cursor.execute(query, values)
    conn.commit()

    cursor.execute("SELECT * FROM pacientes WHERE id_paciente = %s", (id_paciente,))
    paciente_actualizado = cursor.fetchone()

    cursor.close()
    conn.close()

    return paciente_actualizado


def eliminar_paciente(db, id_paciente: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM pacientes WHERE id_paciente = %s", (id_paciente,))
    paciente = cursor.fetchone()

    if paciente:
        cursor.execute("DELETE FROM pacientes WHERE id_paciente = %s", (id_paciente,))
        conn.commit()

    cursor.close()
    conn.close()

    return paciente
