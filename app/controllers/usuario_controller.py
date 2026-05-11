from app.config.database import get_connection
from app.schemas.usuario_schema import UsuarioCreate


def crear_usuario(db, usuario: UsuarioCreate):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        INSERT INTO usuarios (nombre, correo, password, rol)
        VALUES (%s, %s, %s, %s)
    """

    values = (
        usuario.nombre,
        usuario.correo,
        usuario.password,
        usuario.rol
    )

    cursor.execute(query, values)
    conn.commit()

    nuevo_id = cursor.lastrowid

    cursor.execute("SELECT * FROM usuarios WHERE id_usuario = %s", (nuevo_id,))
    nuevo_usuario = cursor.fetchone()

    cursor.close()
    conn.close()

    return nuevo_usuario


def obtener_usuarios(db):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()

    cursor.close()
    conn.close()

    return usuarios


def obtener_usuario(db, id_usuario: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM usuarios WHERE id_usuario = %s", (id_usuario,))
    usuario = cursor.fetchone()

    cursor.close()
    conn.close()

    return usuario


def actualizar_usuario(db, id_usuario: int, datos: UsuarioCreate):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        UPDATE usuarios
        SET nombre=%s, correo=%s, password=%s, rol=%s
        WHERE id_usuario=%s
    """

    values = (
        datos.nombre,
        datos.correo,
        datos.password,
        datos.rol,
        id_usuario
    )

    cursor.execute(query, values)
    conn.commit()

    cursor.execute("SELECT * FROM usuarios WHERE id_usuario = %s", (id_usuario,))
    usuario_actualizado = cursor.fetchone()

    cursor.close()
    conn.close()

    return usuario_actualizado


def eliminar_usuario(db, id_usuario: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM usuarios WHERE id_usuario = %s", (id_usuario,))
    usuario = cursor.fetchone()

    if usuario:
        cursor.execute("DELETE FROM usuarios WHERE id_usuario = %s", (id_usuario,))
        conn.commit()

    cursor.close()
    conn.close()

    return usuario
