from pydantic import BaseModel, EmailStr
from datetime import date
from typing import Optional

class PacienteBase(BaseModel):
    nombre: str
    apellido: str
    fecha_nacimiento: date
    telefono:  Optional[str] = None
    direccion: Optional[str] = None
    correo:  Optional[str] = None


class PacienteCreate(PacienteBase):
    pass


class PacienteResponse(PacienteBase):
    id_paciente: int

    
