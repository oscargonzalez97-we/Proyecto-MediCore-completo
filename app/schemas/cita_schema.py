from pydantic import BaseModel
from datetime import date, time
from datetime import time



class CitaBase(BaseModel):
    id_paciente: int
    id_medico: int
    fecha_cita: date
    hora_cita: time
    estado: str


class CitaCreate(CitaBase):
    pass


class CitaResponse(CitaBase):
    id_cita: int


