from fastapi import HTTPException, status
from app.config.database import get_connection
from app.config.jwt_config import create_access_token

def autenticar_usuario(correo: str, password: str):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT id_usuario, nombre, correo, password, rol
        FROM usuarios
        WHERE correo = %s AND activo = 1
        LIMIT 1
    """
    cursor.execute(query, (correo,))
    user = cursor.fetchone()

    cursor.close()
    conn.close()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales incorrectas"
        )

    # POR AHORA: comparación en texto plano
    if user["password"] != password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales incorrectas"
        )

    token_data = {
        "sub": str(user["id_usuario"]),
        "correo": user["correo"],
        "rol": user["rol"]
    }

    access_token = create_access_token(token_data)

    return {
        "access_token": access_token,
        "rol": user["rol"],
        "nombre": user["nombre"]
    }
