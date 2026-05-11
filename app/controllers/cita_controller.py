from datetime import timedelta
from app.config.database import get_connection
from app.schemas.cita_schema import CitaCreate

def convertir_timedelta_a_hora(td):
    if isinstance(td, timedelta):
        total_seconds = int(td.total_seconds())
        horas = total_seconds // 3600
        minutos = (total_seconds % 3600) // 60
        segundos = total_seconds % 60
        return f"{horas:02d}:{minutos:02d}:{segundos:02d}"
    return td

def normalizar_cita(cita):
    if not cita:
        return None
    cita["hora_cita"] = convertir_timedelta_a_hora(cita["hora_cita"])
    return cita

def obtener_citas(db):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM citas")
    citas = cursor.fetchall()

    citas = [normalizar_cita(c) for c in citas]

    cursor.close()
    conn.close()
    return citas

def obtener_cita(db, id_cita: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM citas WHERE id_cita = %s", (id_cita,))
    cita = cursor.fetchone()

    cursor.close()
    conn.close()
    return normalizar_cita(cita)

def crear_cita(db, cita: CitaCreate):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        INSERT INTO citas (id_paciente, id_medico, fecha_cita, hora_cita, estado)
        VALUES (%s, %s, %s, %s, %s)
    """

    cursor.execute(query, (
        cita.id_paciente,
        cita.id_medico,
        cita.fecha_cita,
        cita.hora_cita,
        cita.estado
    ))
    conn.commit()

    nuevo_id = cursor.lastrowid

    cursor.execute("SELECT * FROM citas WHERE id_cita = %s", (nuevo_id,))
    nueva_cita = cursor.fetchone()

    cursor.close()
    conn.close()
    return normalizar_cita(nueva_cita)

def actualizar_cita(db, id_cita: int, datos: CitaCreate):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        UPDATE citas
        SET id_paciente=%s, id_medico=%s, fecha_cita=%s, hora_cita=%s, estado=%s
        WHERE id_cita=%s
    """

    cursor.execute(query, (
        datos.id_paciente,
        datos.id_medico,
        datos.fecha_cita,
        datos.hora_cita,
        datos.estado,
        id_cita
    ))
    conn.commit()

    cursor.execute("SELECT * FROM citas WHERE id_cita = %s", (id_cita,))
    cita_actualizada = cursor.fetchone()

    cursor.close()
    conn.close()
    return normalizar_cita(cita_actualizada)

def eliminar_cita(db, id_cita: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM citas WHERE id_cita = %s", (id_cita,))
    cita = cursor.fetchone()

    if cita:
        cursor.execute("DELETE FROM citas WHERE id_cita = %s", (id_cita,))
        conn.commit()

    cursor.close()
    conn.close()
    return normalizar_cita(cita)
