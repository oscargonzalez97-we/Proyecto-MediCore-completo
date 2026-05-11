from fastapi import APIRouter, Depends, HTTPException
from typing import Any

from app.config.database import get_db
from app.schemas.resultado_schema import (
    ResultadoCreate,
    ResultadoResponse
)
from app.controllers import resultado_controller

router = APIRouter(
    prefix="/resultados",
    tags=["Resultados"]
)


@router.post("/", response_model=ResultadoResponse)
def crear_resultado(
    resultado: ResultadoCreate,
    db = Depends(get_db)
):
    return resultado_controller.crear_resultado(db, resultado)


@router.get("/", response_model=list[ResultadoResponse])
def obtener_resultados(
    db = Depends(get_db)
):
    return resultado_controller.obtener_resultados(db)


@router.get("/{id_resultado}", response_model=ResultadoResponse)
def obtener_resultado(
    id_resultado: int,
    db = Depends(get_db)
):
    resultado = resultado_controller.obtener_resultado(db, id_resultado)

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Resultado no encontrado"
        )

    return resultado


@router.put("/{id_resultado}")
def actualizar_resultado(
    id_resultado: int,
    datos: ResultadoCreate,
    db = Depends(get_db)
):
    resultado = resultado_controller.actualizar_resultado(db, id_resultado, datos)

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Resultado no encontrado"
        )

    return resultado


@router.delete("/{id_resultado}")
def eliminar_resultado(
    id_resultado: int,
    db = Depends(get_db)
):
    resultado = resultado_controller.eliminar_resultado(db, id_resultado)

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Resultado no encontrado"
        )

    return {"mensaje": "Resultado eliminado"}
