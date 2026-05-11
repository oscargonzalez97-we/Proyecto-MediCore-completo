from app.config.database import get_connection
from app.schemas.resultado_schema import ResultadoCreate


def crear_resultado(db, resultado: ResultadoCreate):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        INSERT INTO resultados (id_paciente, prueba, valor, estado, fecha)
        VALUES (%s, %s, %s, %s, %s)
    """

    values = (
        resultado.id_paciente,
        resultado.prueba,
        resultado.valor,
        resultado.estado,
        resultado.fecha
    )

    cursor.execute(query, values)
    conn.commit()

    nuevo_id = cursor.lastrowid

    cursor.execute("SELECT * FROM resultados WHERE id_resultado = %s", (nuevo_id,))
    nuevo_resultado = cursor.fetchone()

    cursor.close()
    conn.close()

    return nuevo_resultado


def obtener_resultados(db):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM resultados")
    resultados = cursor.fetchall()

    cursor.close()
    conn.close()

    return resultados


def obtener_resultado(db, id_resultado: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM resultados WHERE id_resultado = %s", (id_resultado,))
    resultado = cursor.fetchone()

    cursor.close()
    conn.close()

    return resultado


def actualizar_resultado(db, id_resultado: int, datos: ResultadoCreate):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        UPDATE resultados
        SET id_paciente=%s, prueba=%s, valor=%s, estado=%s, fecha=%s
        WHERE id_resultado=%s
    """

    values = (
        datos.id_paciente,
        datos.prueba,
        datos.valor,
        datos.estado,
        datos.fecha,
        id_resultado
    )

    cursor.execute(query, values)
    conn.commit()

    cursor.execute("SELECT * FROM resultados WHERE id_resultado = %s", (id_resultado,))
    resultado_actualizado = cursor.fetchone()

    cursor.close()
    conn.close()

    return resultado_actualizado


def eliminar_resultado(db, id_resultado: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM resultados WHERE id_resultado = %s", (id_resultado,))
    resultado = cursor.fetchone()

    if resultado:
        cursor.execute("DELETE FROM resultados WHERE id_resultado = %s", (id_resultado,))
        conn.commit()

    cursor.close()
    conn.close()

    return resultado
