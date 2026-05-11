from pydantic import BaseModel

class LoginRequest(BaseModel):
    correo: str
    password: str

class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    rol: str
    nombre: str
