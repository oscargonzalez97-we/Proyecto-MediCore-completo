from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.auth_routes import router as auth_router
from app.routes.paciente_routes import router as paciente_router
from app.routes.medico_routes import router as medico_router
from app.routes.cita_routes import router as cita_router
from app.routes.historial_routes import router as historial_router
from app.routes.medicamento_routes import router as medicamento_router
from app.routes.receta_routes import router as receta_router
from app.routes.detalle_receta_routes import router as detalle_router
from app.routes.resultado_routes import router as resultado_router
from app.routes.usuario_routes import router as usuario_router

app = FastAPI(title="API Expediente Médico")

# 🔥 AQUI VA EL CORS (justo después de crear la app)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # en producción cámbialo por tu dominio
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rutas
app.include_router(auth_router)
app.include_router(paciente_router)
app.include_router(medico_router)
app.include_router(cita_router)
app.include_router(historial_router)
app.include_router(medicamento_router)
app.include_router(receta_router)
app.include_router(detalle_router)
app.include_router(resultado_router)
app.include_router(usuario_router)

@app.get("/")
def home():
    return {"mensaje": "API funcionando correctamente"}
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # o ["http://127.0.0.1:5500"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

