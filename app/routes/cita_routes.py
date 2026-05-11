from fastapi import APIRouter, Depends, HTTPException
from typing import Any

from app.config.database import get_db
from app.schemas.cita_schema import CitaCreate, CitaResponse
from app.controllers import cita_controller

router = APIRouter(
    prefix="/citas",
    tags=["Citas"]
)


@router.post("/", response_model=CitaResponse)
def crear_cita(
    cita: CitaCreate,
    db = Depends(get_db)
):
    return cita_controller.crear_cita(db, cita)


@router.get("/", response_model=list[CitaResponse])
def obtener_citas(
    db = Depends(get_db)
):
    return cita_controller.obtener_citas(db)


@router.get("/{id_cita}", response_model=CitaResponse)
def obtener_cita(
    id_cita: int,
    db = Depends(get_db)
):
    cita = cita_controller.obtener_cita(db, id_cita)

    if not cita:
        raise HTTPException(
            status_code=404,
            detail="Cita no encontrada"
        )

    return cita


@router.put("/{id_cita}")
def actualizar_cita(
    id_cita: int,
    datos: CitaCreate,
    db = Depends(get_db)
):
    cita = cita_controller.actualizar_cita(db, id_cita, datos)

    if not cita:
        raise HTTPException(
            status_code=404,
            detail="Cita no encontrada"
        )

    return cita


@router.delete("/{id_cita}")
def eliminar_cita(
    id_cita: int,
    db = Depends(get_db)
):
    cita = cita_controller.eliminar_cita(db, id_cita)

    if not cita:
        raise HTTPException(
            status_code=404,
            detail="Cita no encontrada"
        )

    return {"mensaje": "Cita eliminada"}
