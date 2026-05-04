from fastapi import APIRouter
from app.models.queries import PacienteModel
from app.schemas.schemas import Paciente

router = APIRouter()

@router.post("/pacientes")
def crear(data: Paciente):
    PacienteModel.crear(data)
    return {"mensaje": "Paciente creado"}

@router.get("/pacientes")
def listar():
    return PacienteModel.listar()

@router.put("/pacientes/{id}")
def actualizar(id: int, data: Paciente):
    PacienteModel.actualizar(id, data)
    return {"mensaje": "Actualizado"}

@router.delete("/pacientes/{id}")
def eliminar(id: int):
    PacienteModel.eliminar(id)
    return {"mensaje": "Eliminado"}

@router.get("/pacientes/{id_paciente}")
def obtener_paciente(id_paciente: int):
    paciente = PacienteModel.obtener(id_paciente)
    if not paciente:
        raise HTTPException(status_code=404, detail="Paciente no encontrado")
    return paciente
