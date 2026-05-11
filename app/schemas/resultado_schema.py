from pydantic import BaseModel
from datetime import date


class ResultadoBase(BaseModel):
    id_paciente: int
    prueba: str
    valor: str
    estado: str
    fecha: date


class ResultadoCreate(ResultadoBase):
    pass


class ResultadoResponse(ResultadoBase):
    id_resultado: int
