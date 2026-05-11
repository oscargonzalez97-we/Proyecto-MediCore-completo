from pydantic import BaseModel


class DetalleRecetaBase(BaseModel):
    id_receta: int
    medicamento: str
    dosis: str
    frecuencia: str
    duracion: str


class DetalleRecetaCreate(DetalleRecetaBase):
    pass


class DetalleRecetaResponse(DetalleRecetaBase):
    id_detalle: int
