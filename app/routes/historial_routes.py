from fastapi import APIRouter, Depends, HTTPException
from typing import Any

from app.config.database import get_db
from app.schemas.historial_schema import (
    HistorialCreate,
    HistorialResponse
)
from app.controllers import historial_controller

router = APIRouter(
    prefix="/historiales",
    tags=["Historial Clinico"]
)


@router.post("/", response_model=HistorialResponse)
def crear_historial(
    historial: HistorialCreate,
    db = Depends(get_db)
):
    return historial_controller.crear_historial(db, historial)


@router.get("/", response_model=list[HistorialResponse])
def obtener_historiales(
    db = Depends(get_db)
):
    return historial_controller.obtener_historiales(db)


@router.get("/{id_historial}", response_model=HistorialResponse)
def obtener_historial(
    id_historial: int,
    db = Depends(get_db)
):
    historial = historial_controller.obtener_historial(db, id_historial)

    if not historial:
        raise HTTPException(
            status_code=404,
            detail="Historial no encontrado"
        )

    return historial


@router.put("/{id_historial}")
def actualizar_historial(
    id_historial: int,
    datos: HistorialCreate,
    db = Depends(get_db)
):
    historial = historial_controller.actualizar_historial(db, id_historial, datos)

    if not historial:
        raise HTTPException(
            status_code=404,
            detail="Historial no encontrado"
        )

    return historial


@router.delete("/{id_historial}")
def eliminar_historial(
    id_historial: int,
    db = Depends(get_db)
):
    historial = historial_controller.eliminar_historial(db, id_historial)

    if not historial:
        raise HTTPException(
            status_code=404,
            detail="Historial no encontrado"
        )

    return {"mensaje": "Historial eliminado"}
