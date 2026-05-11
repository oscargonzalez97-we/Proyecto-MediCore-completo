from fastapi import APIRouter, Depends, HTTPException
from typing import Any

from app.config.database import get_db
from app.schemas.usuario_schema import (
    UsuarioCreate,
    UsuarioResponse
)
from app.controllers import usuario_controller

router = APIRouter(
    prefix="/usuarios",
    tags=["Usuarios"]
)


@router.post("/", response_model=UsuarioResponse)
def crear_usuario(
    usuario: UsuarioCreate,
    db = Depends(get_db)
):
    return usuario_controller.crear_usuario(db, usuario)


@router.get("/", response_model=list[UsuarioResponse])
def obtener_usuarios(
    db = Depends(get_db)
):
    return usuario_controller.obtener_usuarios(db)


@router.get("/{id_usuario}", response_model=UsuarioResponse)
def obtener_usuario(
    id_usuario: int,
    db = Depends(get_db)
):
    usuario = usuario_controller.obtener_usuario(db, id_usuario)

    if not usuario:
        raise HTTPException(
            status_code=404,
            detail="Usuario no encontrado"
        )

    return usuario


@router.put("/{id_usuario}")
def actualizar_usuario(
    id_usuario: int,
    datos: UsuarioCreate,
    db = Depends(get_db)
):
    usuario = usuario_controller.actualizar_usuario(db, id_usuario, datos)

    if not usuario:
        raise HTTPException(
            status_code=404,
            detail="Usuario no encontrado"
        )

    return usuario


@router.delete("/{id_usuario}")
def eliminar_usuario(
    id_usuario: int,
    db = Depends(get_db)
):
    usuario = usuario_controller.eliminar_usuario(db, id_usuario)

    if not usuario:
        raise HTTPException(
            status_code=404,
            detail="Usuario no encontrado"
        )

    return {"mensaje": "Usuario eliminado"}
