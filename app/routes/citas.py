from fastapi import APIRouter, HTTPException
from app.models.queries import CitaModel
from app.schemas.schemas import Cita

router = APIRouter()

@router.post("/citas")
def crear_cita(data: Cita):
    CitaModel.crear(data)
    return {"mensaje": "Cita creada"}

@router.get("/citas")
def listar_citas():
    return CitaModel.listar()

@router.get("/citas/{id_cita}")
def obtener_cita(id_cita: int):
    cita = CitaModel.obtener(id_cita)
    if not cita:
        raise HTTPException(status_code=404, detail="Cita no encontrada")
    return cita


@router.put("/citas/{id_cita}")
def actualizar_cita(id_cita: int, data: Cita):
    actualizado = CitaModel.actualizar(id_cita, data)
    if not actualizado:
        raise HTTPException(status_code=404, detail="Cita no encontrada")
    return {"mensaje": "Cita actualizada"}


@router.delete("/citas/{id_cita}")
def eliminar_cita(id_cita: int):
    eliminado = CitaModel.eliminar(id_cita)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Cita no encontrada")
    return {"mensaje": "Cita eliminada"}
