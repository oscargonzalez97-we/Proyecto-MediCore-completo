from fastapi import APIRouter, Depends, HTTPException
from typing import Any

from app.config.database import get_db
from app.schemas.detalle_receta_schema import (
    DetalleRecetaCreate,
    DetalleRecetaResponse
)
from app.controllers import detalle_receta_controller

router = APIRouter(
    prefix="/detalle_receta",
    tags=["Detalle Receta"]
)


@router.post("/", response_model=DetalleRecetaResponse)
def crear_detalle(
    detalle: DetalleRecetaCreate,
    db = Depends(get_db)
):
    return detalle_receta_controller.crear_detalle(db, detalle)


@router.get("/", response_model=list[DetalleRecetaResponse])
def obtener_detalles(
    db = Depends(get_db)
):
    return detalle_receta_controller.obtener_detalles(db)


@router.get("/{id_detalle}", response_model=DetalleRecetaResponse)
def obtener_detalle(
    id_detalle: int,
    db = Depends(get_db)
):
    detalle = detalle_receta_controller.obtener_detalle(db, id_detalle)

    if not detalle:
        raise HTTPException(
            status_code=404,
            detail="Detalle no encontrado"
        )

    return detalle


@router.put("/{id_detalle}")
def actualizar_detalle(
    id_detalle: int,
    datos: DetalleRecetaCreate,
    db = Depends(get_db)
):
    detalle = detalle_receta_controller.actualizar_detalle(db, id_detalle, datos)

    if not detalle:
        raise HTTPException(
            status_code=404,
            detail="Detalle no encontrado"
        )

    return detalle


@router.delete("/{id_detalle}")
def eliminar_detalle(
    id_detalle: int,
    db = Depends(get_db)
):
    detalle = detalle_receta_controller.eliminar_detalle(db, id_detalle)

    if not detalle:
        raise HTTPException(
            status_code=404,
            detail="Detalle no encontrado"
        )

    return {"mensaje": "Detalle eliminado"}
