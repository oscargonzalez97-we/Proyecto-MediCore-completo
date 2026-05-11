import mysql.connector
from mysql.connector import Error

# Conexión normal
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="clinica_user",
        password="1234",
        database="expediente_db",
        auth_plugin="mysql_native_password"
    )

# Simulación de get_db estilo SQLAlchemy
def get_db():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        yield cursor
    finally:
        cursor.close()
        conn.close()
