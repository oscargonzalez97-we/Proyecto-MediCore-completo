from pydantic import BaseModel, EmailStr


class MedicoBase(BaseModel):
    nombre: str
    especialidad: str
    telefono: str
    correo: EmailStr


class MedicoCreate(MedicoBase):
    pass


class MedicoResponse(MedicoBase):
    id_medico: int

