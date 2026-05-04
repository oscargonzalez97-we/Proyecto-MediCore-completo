from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import pacientes, medicos, citas, historial, medicamentos, resultados

app = FastAPI()

# 🔥 SOLUCIÓN CORS (esto es lo que te falta)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # en producción cambias esto
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rutas
app.include_router(pacientes.router)
app.include_router(medicos.router)
app.include_router(citas.router)
app.include_router(historial.router)
app.include_router(medicamentos.router)
app.include_router(resultados.router)

from app.models.queries import (
    PacienteModel,
    CitaModel,
    HistorialModel,
    MedicamentoModel,
    ResultadoModel
)

@app.get("/expediente/{id_paciente}")
def expediente(id_paciente: int):
    return {
        "paciente": PacienteModel.obtener(id_paciente),
        "citas": CitaModel.listar_por_paciente(id_paciente),
        "historial": HistorialModel.listar_por_paciente(id_paciente),
        "medicamentos": MedicamentoModel.listar_por_paciente(id_paciente),
        "resultados": ResultadoModel.listar_por_paciente(id_paciente)
    }
