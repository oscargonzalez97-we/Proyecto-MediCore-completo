from fastapi import APIRouter
from app.schemas.auth_schema import LoginRequest, LoginResponse
from app.controllers.auth_controller import autenticar_usuario

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login", response_model=LoginResponse)
def login(request: LoginRequest):
    result = autenticar_usuario(request.correo, request.password)
    return {
        "access_token": result["access_token"],
        "token_type": "bearer",
        "rol": result["rol"],
        "nombre": result["nombre"]
    }
