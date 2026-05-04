from fastapi import APIRouter, HTTPException
from app.models.queries import MedicamentoModel
from app.schemas.schemas import Medicamento

router = APIRouter()

@router.post("/medicamentos")
def crear(data: Medicamento):
    MedicamentoModel.crear(data)
    return {"mensaje": "Medicamento creado"}

@router.get("/medicamentos")
def listar():
    return MedicamentoModel.listar()

@router.get("/medicamentos/{id_medicamento}")
def obtener_medicamento(id_medicamento: int):
    m = MedicamentoModel.obtener(id_medicamento)
    if not m:
        raise HTTPException(status_code=404, detail="Medicamento no encontrado")
    return m

@router.put("/medicamentos/{id_medicamento}")
def actualizar(id_medicamento: int, data: Medicamento):
    MedicamentoModel.actualizar(id_medicamento, data)
    return {"mensaje": "Actualizado"}

@router.delete("/medicamentos/{id_medicamento}")
def eliminar(id_medicamento: int):
    MedicamentoModel.eliminar(id_medicamento)
    return {"mensaje": "Eliminado"}
