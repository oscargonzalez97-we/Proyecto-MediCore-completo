from fastapi import APIRouter
from app.models.queries import ResultadoModel
from app.schemas.schemas import Resultado

router = APIRouter()

@router.post("/resultados")
def crear(data: Resultado):
    ResultadoModel.crear(data)
    return {"mensaje": "Resultado creado"}

@router.get("/resultados")
def listar():
    return ResultadoModel.listar()

@router.put("/resultados/{id}")
def actualizar(id: int, data: Resultado):
    ResultadoModel.actualizar(id, data)
    return {"mensaje": "Actualizado"}

@router.delete("/resultados/{id}")
def eliminar(id: int):
    ResultadoModel.eliminar(id)
    return {"mensaje": "Eliminado"}
@router.get("/resultados/{id}")
def obtener(id: int):
    return ResultadoModel.obtener(id)
