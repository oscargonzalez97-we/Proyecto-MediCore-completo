from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


class UsuarioBase(BaseModel):
    nombre: str
    correo: EmailStr
    password: str
    rol: str = "admin"

    id_paciente: Optional[int] = None
    id_medico: Optional[int] = None

    activo: bool = True


class UsuarioCreate(UsuarioBase):
    pass


class UsuarioResponse(BaseModel):
    id_usuario: int
    nombre: str
    correo: EmailStr
    rol: str

    id_paciente: Optional[int]
    id_medico: Optional[int]

    activo: bool
    fecha_creacion: datetime

   
