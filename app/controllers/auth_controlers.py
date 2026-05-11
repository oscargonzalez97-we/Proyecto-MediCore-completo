import mysql.connector
from datetime import datetime, timedelta
from jose import jwt

# Clave secreta para JWT
SECRET_KEY = "supersecreto"
ALGORITHM = "HS256"

# Conexión a MySQL
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="expediente"
    )

def crear_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(hours=8)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def autenticar_usuario(correo: str, password: str):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM usuarios WHERE correo = %s", (correo,))
    usuario = cursor.fetchone()

    cursor.close()
    conn.close()

    # Usuario no existe
    if not usuario:
        return None

    # Contraseña incorrecta (texto plano)
    if usuario["password"] != password:
        return None

    # Crear token
    token = crear_token({
        "sub": usuario["correo"],
        "rol": usuario["rol"]
    })

    return {
        "access_token": token,
        "rol": usuario["rol"],
        "nombre": usuario["nombre"],
        "id_usuario": usuario["id_usuario"],
        "id_paciente": usuario["id_paciente"],
        "id_medico": usuario["id_medico"]
    }
