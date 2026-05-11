from pydantic import BaseModel
from datetime import date


class HistorialBase(BaseModel):
    id_paciente: int
    diagnostico: str
    tratamiento: str
    fecha: date


class HistorialCreate(HistorialBase):
    pass


class HistorialResponse(HistorialBase):
    id_historial: int
