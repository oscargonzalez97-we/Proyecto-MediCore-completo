from fastapi import APIRouter, Depends, HTTPException
from typing import Any

from app.config.database import get_db
from app.schemas.medicamento_schema import (
    MedicamentoCreate,
    MedicamentoResponse
)
from app.controllers import medicamento_controller

router = APIRouter(
    prefix="/medicamentos",
    tags=["Medicamentos"]
)


@router.post("/", response_model=MedicamentoResponse)
def crear_medicamento(
    medicamento: MedicamentoCreate,
    db = Depends(get_db)
):
    return medicamento_controller.crear_medicamento(db, medicamento)


@router.get("/", response_model=list[MedicamentoResponse])
def obtener_medicamentos(
    db = Depends(get_db)
):
    return medicamento_controller.obtener_medicamentos(db)


@router.get("/{id_medicamento}", response_model=MedicamentoResponse)
def obtener_medicamento(
    id_medicamento: int,
    db = Depends(get_db)
):
    medicamento = medicamento_controller.obtener_medicamento(db, id_medicamento)

    if not medicamento:
        raise HTTPException(
            status_code=404,
            detail="Medicamento no encontrado"
        )

    return medicamento


@router.put("/{id_medicamento}")
def actualizar_medicamento(
    id_medicamento: int,
    datos: MedicamentoCreate,
    db = Depends(get_db)
):
    medicamento = medicamento_controller.actualizar_medicamento(db, id_medicamento, datos)

    if not medicamento:
        raise HTTPException(
            status_code=404,
            detail="Medicamento no encontrado"
        )

    return medicamento


@router.delete("/{id_medicamento}")
def eliminar_medicamento(
    id_medicamento: int,
    db = Depends(get_db)
):
    medicamento = medicamento_controller.eliminar_medicamento(db, id_medicamento)

    if not medicamento:
        raise HTTPException(
            status_code=404,
            detail="Medicamento no encontrado"
        )

    return {"mensaje": "Medicamento eliminado"}
