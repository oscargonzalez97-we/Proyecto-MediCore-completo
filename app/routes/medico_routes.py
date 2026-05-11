from fastapi import APIRouter, Depends, HTTPException

from app.config.database import get_db
from app.schemas.medico_schema import (
    MedicoCreate,
    MedicoResponse
)
from app.controllers import medico_controller

router = APIRouter(
    prefix="/medicos",
    tags=["Medicos"]
)


@router.post("/", response_model=MedicoResponse)
def crear_medico(
    medico: MedicoCreate,
    db = Depends(get_db)
):
    return medico_controller.crear_medico(db, medico)


@router.get("/", response_model=list[MedicoResponse])
def obtener_medicos(
    db = Depends(get_db)
):
    return medico_controller.obtener_medicos(db)


@router.get("/{id_medico}", response_model=MedicoResponse)
def obtener_medico(
    id_medico: int,
    db = Depends(get_db)
):
    medico = medico_controller.obtener_medico(db, id_medico)

    if not medico:
        raise HTTPException(
            status_code=404,
            detail="Médico no encontrado"
        )

    return medico


@router.put("/{id_medico}")
def actualizar_medico(
    id_medico: int,
    datos: MedicoCreate,
    db = Depends(get_db)
):
    medico = medico_controller.actualizar_medico(db, id_medico, datos)

    if not medico:
        raise HTTPException(
            status_code=404,
            detail="Médico no encontrado"
        )

    return medico


@router.delete("/{id_medico}")
def eliminar_medico(
    id_medico: int,
    db = Depends(get_db)
):
    medico = medico_controller.eliminar_medico(db, id_medico)

    if not medico:
        raise HTTPException(
            status_code=404,
            detail="Médico no encontrado"
        )

    return {"mensaje": "Médico eliminado"}
