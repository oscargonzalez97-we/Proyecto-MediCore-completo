from fastapi import APIRouter, HTTPException
from app.models.queries import HistorialModel
from app.schemas.schemas import Historial

router = APIRouter()

@router.get("/historial")
def listar_historial():
    return HistorialModel.listar()

@router.get("/historial/{id_historial}")
def obtener_historial(id_historial: int):
    h = HistorialModel.obtener(id_historial)
    if not h:
        raise HTTPException(status_code=404, detail="Registro no encontrado")
    return h

@router.post("/historial")
def crear_historial(data: Historial):
    HistorialModel.crear(data)
    return {"mensaje": "Historial creado"}

@router.put("/historial/{id_historial}")
def actualizar_historial(id_historial: int, data: Historial):
    actualizado = HistorialModel.actualizar(id_historial, data)
    if not actualizado:
        raise HTTPException(status_code=404, detail="Registro no encontrado")
    return {"mensaje": "Historial actualizado"}

@router.delete("/historial/{id_historial}")
def eliminar_historial(id_historial: int):
    eliminado = HistorialModel.eliminar(id_historial)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Registro no encontrado")
    return {"mensaje": "Historial eliminado"}
