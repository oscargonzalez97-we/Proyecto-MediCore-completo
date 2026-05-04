from app.db.database import get_db_connection
from datetime import timedelta


# ================= PACIENTES =================
class PacienteModel:

    @staticmethod
    def crear(data):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = """
        INSERT INTO pacientes (nombre, apellido, fecha_nacimiento, telefono, direccion, correo)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        cursor.execute(query, (
            data.nombre, data.apellido, data.fecha_nacimiento,
            data.telefono, data.direccion, data.correo
        ))
        conn.commit()
        conn.close()

    @staticmethod
    def listar():
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM pacientes")
        data = cursor.fetchall()
        conn.close()
        return data

    @staticmethod
    def actualizar(id, data):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = """
        UPDATE pacientes SET nombre=%s, apellido=%s, fecha_nacimiento=%s,
        telefono=%s, direccion=%s, correo=%s
        WHERE id_paciente=%s
        """
        cursor.execute(query, (
            data.nombre, data.apellido, data.fecha_nacimiento,
            data.telefono, data.direccion, data.correo, id
        ))
        conn.commit()
        conn.close()

    @staticmethod
    def eliminar(id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM pacientes WHERE id_paciente=%s", (id,))
        conn.commit()
        conn.close()

    @staticmethod
    def obtener(id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM pacientes WHERE id_paciente=%s", (id,))
        data = cursor.fetchone()
        conn.close()
        return data
    @staticmethod
    def obtener(id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM pacientes WHERE id_paciente=%s", (id,))
        data = cursor.fetchone()
        conn.close()
        return data



# ================= MEDICOS =================
class MedicoModel:

    @staticmethod
    def crear(data):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = """
        INSERT INTO medicos (nombre, especialidad, telefono, correo)
        VALUES (%s, %s, %s, %s)
        """
        cursor.execute(query, (
            data.nombre, data.especialidad,
            data.telefono, data.correo
        ))
        conn.commit()
        conn.close()

    @staticmethod
    def listar():
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM medicos")
        data = cursor.fetchall()
        conn.close()
        return data

    @staticmethod
    def actualizar(id, data):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = """
        UPDATE medicos SET nombre=%s, especialidad=%s, telefono=%s, correo=%s
        WHERE id_medico=%s
        """
        cursor.execute(query, (
            data.nombre, data.especialidad,
            data.telefono, data.correo, id
        ))
        conn.commit()
        filas = cursor.rowcount
        conn.close()
        return filas > 0

    @staticmethod
    def obtener(id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM medicos WHERE id_medico=%s", (id,))
        data = cursor.fetchone()
        conn.close()
        return data


    @staticmethod
    def eliminar(id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM medicos WHERE id_medico=%s", (id,))
        conn.commit()
        filas = cursor.rowcount
        conn.close()
        return filas > 0



# ================= CITAS =================
class CitaModel:

    @staticmethod
    def crear(data):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = """
        INSERT INTO citas (id_paciente, id_medico, fecha_cita, hora_cita, estado)
        VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(query, (
            data.id_paciente, data.id_medico,
            data.fecha_cita, data.hora_cita, data.estado
        ))
        conn.commit()
        conn.close()

    @staticmethod
    def listar():
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM citas")
        data = cursor.fetchall()
        conn.close()
       
        from datetime import timedelta

        for c in data:
            if isinstance(c["hora_cita"], timedelta):
                total_seconds = c["hora_cita"].seconds
                horas = total_seconds // 3600
                minutos = (total_seconds % 3600) // 60
                c["hora_cita"] = f"{horas:02d}:{minutos:02d}"

        return data


    @staticmethod
    def actualizar(id, data):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = """
        UPDATE citas SET id_paciente=%s, id_medico=%s, fecha_cita=%s, hora_cita=%s, estado=%s
        WHERE id_cita=%s
        """
        cursor.execute(query, (
            data.id_paciente,
            data.id_medico,
            data.fecha_cita,
            data.hora_cita,
            data.estado,
            id
        ))
        conn.commit()
        filas = cursor.rowcount
        conn.close()
        return filas > 0


    @staticmethod
    def eliminar(id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM citas WHERE id_cita=%s", (id,))
        conn.commit()
        filas = cursor.rowcount
        conn.close()
        return filas > 0
    
    @staticmethod
    def obtener(id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM citas WHERE id_cita=%s", (id,))
        data = cursor.fetchone()
        conn.close()
        if data and isinstance(data["hora_cita"], timedelta):
            total_seconds = data["hora_cita"].seconds
            horas = total_seconds // 3600
            minutos = (total_seconds % 3600) // 60
            data["hora_cita"] = f"{horas:02d}:{minutos:02d}"

            return data
    @staticmethod
    def listar_por_paciente(id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM citas WHERE id_paciente=%s", (id,))
        data = cursor.fetchall()
        conn.close()
        return data



# ================= HISTORIAL =================
class HistorialModel:

    @staticmethod
    def crear(data):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = """
        INSERT INTO historial_clinico (id_paciente, diagnostico, tratamiento, fecha)
        VALUES (%s, %s, %s, %s)
        """
        cursor.execute(query, (
            data.id_paciente, data.diagnostico,
            data.tratamiento, data.fecha
        ))
        conn.commit()
        conn.close()

    @staticmethod
    def listar():
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM historial_clinico")
        data = cursor.fetchall()
        conn.close()
        return data
    @staticmethod
    def obtener(id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM historial_clinico WHERE id_historial=%s", (id,))
        data = cursor.fetchone()
        conn.close()
        return data

    @staticmethod
    def actualizar(id, data):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = """
        UPDATE historial_clinico
        SET id_paciente=%s, diagnostico=%s, tratamiento=%s, fecha=%s
        WHERE id_historial=%s
        """
        cursor.execute(query, (
            data.id_paciente,
            data.diagnostico,
            data.tratamiento,
            data.fecha,
            id
        ))
        conn.commit()
        filas = cursor.rowcount
        conn.close()
        return filas > 0


    @staticmethod
    def eliminar(id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM historial_clinico WHERE id_historial=%s", (id,))
        conn.commit()
        filas = cursor.rowcount
        conn.close()
        return filas > 0

    @staticmethod
    def listar_por_paciente(id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM historial WHERE id_paciente=%s", (id,))
        data = cursor.fetchall()
        conn.close()
        return data

# ================= MEDICAMENTOS =================
class MedicamentoModel:

    @staticmethod
    def crear(data):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = """
        INSERT INTO medicamentos (id_paciente, nombre, dosis, frecuencia, estado)
        VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(query, (
            data.id_paciente, data.nombre,
            data.dosis, data.frecuencia, data.estado
        ))
        conn.commit()
        conn.close()

    @staticmethod
    def listar():
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM medicamentos")
        data = cursor.fetchall()
        conn.close()
        return data
    @staticmethod
    def obtener(id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM medicamentos WHERE id_medicamento=%s", (id,))
        data = cursor.fetchone()
        conn.close()
        return data

    @staticmethod
    def actualizar(id, data):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = """
        UPDATE medicamentos
        SET id_paciente=%s,
           nombre=%s,
           dosis=%s,
           frecuencia=%s,
           estado=%s
         WHERE id_medicamento=%s
        """
        cursor.execute(query, (
            data.id_paciente,
            data.nombre,
            data.dosis,
            data.frecuencia,
            data.estado,
            id
        ))
        conn.commit()
        filas = cursor.rowcount
        conn.close()
        return filas > 0


    @staticmethod
    def eliminar(id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM medicamentos WHERE id_medicamento=%s", (id,))
        conn.commit()
        conn.close()


# ================= RESULTADOS =================
class ResultadoModel:

    @staticmethod
    def crear(data):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = """
        INSERT INTO resultados (id_paciente, prueba, valor, estado, fecha)
        VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(query, (
            data.id_paciente, data.prueba,
            data.valor, data.estado, data.fecha
        ))
        conn.commit()
        conn.close()

    @staticmethod
    def listar():
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM resultados")
        data = cursor.fetchall()
        conn.close()
        return data

    @staticmethod
    def actualizar(id, data):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = """
        UPDATE resultados SET id_paciente=%s, prueba=%s,
        valor=%s, estado=%s, fecha=%s
        WHERE id_resultado=%s
        """
        cursor.execute(query, (
            data.id_paciente, data.prueba,
            data.valor, data.estado,
            data.fecha, id
        ))
        conn.commit()
        conn.close()

    @staticmethod
    def eliminar(id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM resultados WHERE id_resultado=%s", (id,))
        conn.commit()
        conn.close()
    @staticmethod
    def obtener(id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM resultados WHERE id_resultado=%s", (id,))
        data = cursor.fetchone()
        conn.close()
        return data
    @staticmethod
    def listar_por_paciente(id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM resultados WHERE id_paciente=%s", (id,))
        data = cursor.fetchall()
        conn.close()
        return data
