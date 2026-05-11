from pydantic import BaseModel


class MedicamentoBase(BaseModel):
    id_paciente: int
    nombre: str
    dosis: str
    frecuencia: str
    estado: str


class MedicamentoCreate(MedicamentoBase):
    pass


class MedicamentoResponse(MedicamentoBase):
    id_medicamento: int

