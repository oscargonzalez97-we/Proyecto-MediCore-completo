from fastapi import APIRouter, Depends, HTTPException
from typing import Any

from app.config.database import get_db
from app.schemas.paciente_schema import (
    PacienteCreate,
    PacienteResponse
)
from app.controllers import paciente_controller

router = APIRouter(
    prefix="/pacientes",
    tags=["Pacientes"]
)


@router.post("/", response_model=PacienteResponse)
def crear_paciente(
    paciente: PacienteCreate,
    db = Depends(get_db)
):
    return paciente_controller.crear_paciente(db, paciente)


@router.get("/", response_model=list[PacienteResponse])
def obtener_pacientes(
    db = Depends(get_db)
):
    return paciente_controller.obtener_pacientes(db)


@router.get("/{id_paciente}", response_model=PacienteResponse)
def obtener_paciente(
    id_paciente: int,
    db = Depends(get_db)
):
    paciente = paciente_controller.obtener_paciente(db, id_paciente)

    if not paciente:
        raise HTTPException(
            status_code=404,
            detail="Paciente no encontrado"
        )

    return paciente


@router.put("/{id_paciente}")
def actualizar_paciente(
    id_paciente: int,
    datos: PacienteCreate,
    db = Depends(get_db)
):
    paciente = paciente_controller.actualizar_paciente(db, id_paciente, datos)

    if not paciente:
        raise HTTPException(
            status_code=404,
            detail="Paciente no encontrado"
        )

    return paciente


@router.delete("/{id_paciente}")
def eliminar_paciente(
    id_paciente: int,
    db = Depends(get_db)
):
    paciente = paciente_controller.eliminar_paciente(db, id_paciente)

    if not paciente:
        raise HTTPException(
            status_code=404,
            detail="Paciente no encontrado"
        )

    return {"mensaje": "Paciente eliminado"}
