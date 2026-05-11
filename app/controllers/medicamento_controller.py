from app.config.database import get_connection
from app.schemas.medicamento_schema import MedicamentoCreate


def crear_medicamento(db, medicamento: MedicamentoCreate):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        INSERT INTO medicamentos (id_paciente, nombre, dosis, frecuencia, estado)
        VALUES (%s, %s, %s, %s, %s)
    """

    values = (
        medicamento.id_paciente,
        medicamento.nombre,
        medicamento.dosis,
        medicamento.frecuencia,
        medicamento.estado
    )

    cursor.execute(query, values)
    conn.commit()

    nuevo_id = cursor.lastrowid

    cursor.execute("SELECT * FROM medicamentos WHERE id_medicamento = %s", (nuevo_id,))
    nuevo_medicamento = cursor.fetchone()

    cursor.close()
    conn.close()

    return nuevo_medicamento


def obtener_medicamentos(db):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM medicamentos")
    medicamentos = cursor.fetchall()

    cursor.close()
    conn.close()

    return medicamentos


def obtener_medicamento(db, id_medicamento: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM medicamentos WHERE id_medicamento = %s", (id_medicamento,))
    medicamento = cursor.fetchone()

    cursor.close()
    conn.close()

    return medicamento


def actualizar_medicamento(db, id_medicamento: int, datos: MedicamentoCreate):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        UPDATE medicamentos
        SET id_paciente=%s, nombre=%s, dosis=%s, frecuencia=%s, estado=%s
        WHERE id_medicamento=%s
    """

    values = (
        datos.id_paciente,
        datos.nombre,
        datos.dosis,
        datos.frecuencia,
        datos.estado,
        id_medicamento
    )

    cursor.execute(query, values)
    conn.commit()

    cursor.execute("SELECT * FROM medicamentos WHERE id_medicamento = %s", (id_medicamento,))
    medicamento_actualizado = cursor.fetchone()

    cursor.close()
    conn.close()

    return medicamento_actualizado


def eliminar_medicamento(db, id_medicamento: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM medicamentos WHERE id_medicamento = %s", (id_medicamento,))
    medicamento = cursor.fetchone()

    if medicamento:
        cursor.execute("DELETE FROM medicamentos WHERE id_medicamento = %s", (id_medicamento,))
        conn.commit()

    cursor.close()
    conn.close()

    return medicamento
