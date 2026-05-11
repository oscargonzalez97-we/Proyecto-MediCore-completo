from pydantic import BaseModel
from datetime import date


class RecetaBase(BaseModel):
    id_paciente: int
    id_medico: int
    diagnostico: str
    indicaciones: str
    fecha: date
    estado: str


class RecetaCreate(RecetaBase):
    pass


class RecetaResponse(RecetaBase):
    id_receta: int

 
