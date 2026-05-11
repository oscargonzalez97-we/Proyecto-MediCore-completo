from fastapi import APIRouter, Depends, HTTPException
from typing import Any

from app.config.database import get_db
from app.schemas.receta_schema import (
    RecetaCreate,
    RecetaResponse
)
from app.controllers import receta_controller

router = APIRouter(
    prefix="/recetas",
    tags=["Recetas"]
)


@router.post("/", response_model=RecetaResponse)
def crear_receta(
    receta: RecetaCreate,
    db = Depends(get_db)
):
    return receta_controller.crear_receta(db, receta)


@router.get("/", response_model=list[RecetaResponse])
def obtener_recetas(
    db = Depends(get_db)
):
    return receta_controller.obtener_recetas(db)


@router.get("/{id_receta}", response_model=RecetaResponse)
def obtener_receta(
    id_receta: int,
    db = Depends(get_db)
):
    receta = receta_controller.obtener_receta(db, id_receta)

    if not receta:
        raise HTTPException(
            status_code=404,
            detail="Receta no encontrada"
        )

    return receta


@router.put("/{id_receta}")
def actualizar_receta(
    id_receta: int,
    datos: RecetaCreate,
    db = Depends(get_db)
):
    receta = receta_controller.actualizar_receta(db, id_receta, datos)

    if not receta:
        raise HTTPException(
            status_code=404,
            detail="Receta no encontrada"
        )

    return receta


@router.delete("/{id_receta}")
def eliminar_receta(
    id_receta: int,
    db = Depends(get_db)
):
    receta = receta_controller.eliminar_receta(db, id_receta)

    if not receta:
        raise HTTPException(
            status_code=404,
            detail="Receta no encontrada"
        )

    return {"mensaje": "Receta eliminada"}
