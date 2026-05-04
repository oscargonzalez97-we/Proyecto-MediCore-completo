from pydantic import BaseModel
from datetime import date, time

# ================= PACIENTE =================
class Paciente(BaseModel):
    nombre: str
    apellido: str
    fecha_nacimiento: date
    telefono: str
    direccion: str
    correo: str


# ================= MEDICO =================
class Medico(BaseModel):
    nombre: str
    especialidad: str
    telefono: str
    correo: str


# ================= CITA =================
class Cita(BaseModel):
    id_paciente: int
    id_medico: int
    fecha_cita: date
    hora_cita: time
    estado: str


# ================= HISTORIAL =================
class Historial(BaseModel):
    id_paciente: int
    diagnostico: str
    tratamiento: str
    fecha: date


# ================= MEDICAMENTO =================
class Medicamento(BaseModel):
    id_paciente: int
    nombre: str
    dosis: str
    frecuencia: str
    estado: str


# ================= RESULTADO =================
class Resultado(BaseModel):
    id_paciente: int
    prueba: str
    valor: str
    estado: str
    fecha: date