from fastapi import APIRouter, HTTPException
from app.models.queries import MedicoModel
from app.schemas.schemas import Medico

router = APIRouter()

@router.get("/medicos")
def listar_medicos():
    return MedicoModel.listar()

@router.get("/medicos/{id_medico}")
def obtener_medico(id_medico: int):
    medico = MedicoModel.obtener(id_medico)
    if not medico:
        raise HTTPException(status_code=404, detail="Médico no encontrado")
    return medico

@router.post("/medicos")
def crear_medico(data: Medico):
    MedicoModel.crear(data)
    return {"mensaje": "Médico creado"}

@router.put("/medicos/{id_medico}")
def actualizar_medico(id_medico: int, data: Medico):
    actualizado = MedicoModel.actualizar(id_medico, data)
    if not actualizado:
        raise HTTPException(status_code=404, detail="Médico no encontrado")
    return {"mensaje": "Médico actualizado"}

@router.delete("/medicos/{id_medico}")
def eliminar_medico(id_medico: int):
    eliminado = MedicoModel.eliminar(id_medico)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Médico no encontrado")
    return {"mensaje": "Médico eliminado"}
