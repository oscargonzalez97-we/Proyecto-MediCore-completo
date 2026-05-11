/* ==========================================
   MEDICORE — Sistema de Expediente Médico
   app.js (corregido)
   ========================================== */

const API = 'http://127.0.0.1:8000';
// ==========================
// LOGIN CON ROLES
// ==========================
document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("loginForm");
    if (form) {
        form.addEventListener("submit", login);
    }
});

async function login(e) {
    e.preventDefault();

    const correo = document.getElementById("correo").value.trim();
    const password = document.getElementById("password").value.trim();
    const rol = document.getElementById("rol").value;

    if (!correo || !password || !rol) {
        alert("Todos los campos son obligatorios");
        return;
    }

    try {
        const res = await fetch(`${API}/auth/login`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ correo, password })
        });

        const data = await res.json();

        if (!res.ok) {
            alert(data.detail || "Error al iniciar sesión");
            return;
        }

        // Guardar datos
        localStorage.setItem("token", data.token);
        localStorage.setItem("nombre", data.nombre);
        localStorage.setItem("rol", rol);

        // Redirigir según rol
        redirectByRole();

    } catch (err) {
        alert("Error de conexión con el servidor");
    }
}
function logout() {
    localStorage.clear();
    window.location.href = "login.html";
}

// ==========================
// REDIRECCIÓN POR ROL
// ==========================
function redirectByRole() {
    const rol = localStorage.getItem("rol");

    if (rol === "admin") {
        window.location.href = "index.html";
    } else if (rol === "medico") {
        window.location.href = "dashboard_medico.html";
    } else if (rol === "paciente") {
        window.location.href = "dashboard_paciente.html";
    } else {
        window.location.href = "login.html";
    }
}

// ==========================
// PROTEGER PÁGINAS
// ==========================
function requireRole(rolesPermitidos) {
    const rol = localStorage.getItem("rol");
    if (!rol || !rolesPermitidos.includes(rol)) {
        window.location.href = "login.html";
    }
}
/* ==========================================
   UTILIDADES
   ========================================== */

function showToast(msg, type = 'success') {
  const t = document.getElementById('toast');
  t.textContent = msg;
  t.className = `toast ${type} show`;
  setTimeout(() => { t.className = 'toast'; }, 3500);
}

function setCurrentDate() {
  const el = document.getElementById('currentDate');
  if (!el) return;
  const now = new Date();
  el.textContent = now.toLocaleDateString('es-MX', {
    weekday: 'long', year: 'numeric', month: 'long', day: 'numeric'
  });
}

function toggleForm(id) {
  const el = document.getElementById(id);
  if (!el) return;
  el.classList.toggle('open');
}

function renderTableRows(tbody, colCount, rows) {
  if (!rows || rows.length === 0) {
    tbody.innerHTML = `<tr><td colspan="${colCount}" class="empty-row">Sin registros encontrados</td></tr>`;
    return;
  }
  tbody.innerHTML = rows.join('');
}

function estadoBadge(estado) {
  const cls = `estado-${(estado || 'activo').toLowerCase()}`;
  return `<span class="estado-badge ${cls}">${estado || '—'}</span>`;
}

async function apiFetch(method, endpoint, body = null) {
  const opts = {
    method,
    headers: { 'Content-Type': 'application/json' }
  };
  if (body) opts.body = JSON.stringify(body);

  const res = await fetch(`${API}${endpoint}`, opts);
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.detail || `Error ${res.status}`);
  }
  return await res.json();
}

/* ==========================================
   NAVEGACIÓN
   ========================================== */

const SECTION_LABELS = {
  dashboard:    'Dashboard',
  pacientes:    'Pacientes',
  medicos:      'Médicos',
  citas:        'Citas',
  historial:    'Historial Clínico',
  medicamentos: 'Medicamentos',
  resultados:   'Resultados de Laboratorio'
};

const SECTION_LOADERS = {
  dashboard:    loadDashboard,
  pacientes:    cargarPacientes,
  medicos:      cargarMedicos,
  citas:        cargarCitas,
  historial:    cargarHistorial,
  medicamentos: cargarMedicamentos,
  resultados:   cargarResultados
};

function navigate(sectionId) {
  document.querySelectorAll('.section').forEach(s => s.classList.remove('active'));
  document.querySelectorAll('.nav-item').forEach(n => n.classList.remove('active'));

  const section = document.getElementById(`section-${sectionId}`);
  if (section) section.classList.add('active');

  const navItem = document.querySelector(`.nav-item[data-section="${sectionId}"]`);
  if (navItem) navItem.classList.add('active');

  const titleEl = document.getElementById('topbarTitle');
  if (titleEl) titleEl.textContent = SECTION_LABELS[sectionId] || sectionId;

  document.getElementById('sidebar').classList.remove('open');

  if (sectionId === 'citas' || sectionId === 'historial' || sectionId === 'resultados') {
    cargarSelects();
  }

  if (SECTION_LOADERS[sectionId]) SECTION_LOADERS[sectionId]();
}

/* ==========================================
   DASHBOARD
   ========================================== */

async function loadDashboard() {
  setCurrentDate();
  try {
    const [pac, citas, med, res] = await Promise.allSettled([
      apiFetch('GET', '/pacientes'),
      apiFetch('GET', '/citas'),
      apiFetch('GET', '/medicos'),
      apiFetch('GET', '/resultados')
    ]);

    document.getElementById('statPacientes').textContent =
      pac.status === 'fulfilled' ? (pac.value?.length ?? '—') : '—';
    document.getElementById('statCitas').textContent =
      citas.status === 'fulfilled' ? (citas.value?.length ?? '—') : '—';
    document.getElementById('statMedicos').textContent =
      med.status === 'fulfilled' ? (med.value?.length ?? '—') : '—';
    document.getElementById('statResultados').textContent =
      res.status === 'fulfilled' ? (res.value?.length ?? '—') : '—';
  } catch {
    // silencioso
  }
}
async function login() {
  const correo = document.getElementById("login-correo").value;
  const password = document.getElementById("login-password").value;

  const res = await fetch("http://127.0.0.1:8000/auth/login", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ correo, password })
  });

  const data = await res.json();

  if (res.ok) {
    localStorage.setItem("token", data.token);
    window.location.href = "index.html";
  } else {
    alert(data.detail);
  }
}

/* ==========================================
   PACIENTES
   ========================================== */

async function cargarPacientes() {
  const tbody = document.querySelector('#tabla-pacientes tbody');
  tbody.innerHTML = `<tr><td colspan="8" class="empty-row"><i class="fa-solid fa-spinner fa-spin"></i> Cargando...</td></tr>`;

  try {
    const data = await apiFetch('GET', '/pacientes');
    const rows = (data || []).map((p, i) => `
      <tr>
        <td>${p.id_paciente ?? p.id ?? i + 1}</td>
        <td><strong>${p.nombre ?? '—'}</strong></td>
        <td>${p.apellido ?? '—'}</td>
        <td>${p.fecha_nacimiento ?? '—'}</td>
        <td>${p.telefono ?? '—'}</td>
        <td>${p.correo ?? '—'}</td>
        <td>${p.direccion ?? '—'}</td>

        <td class="acciones">
          <button class="btn-edit" onclick="abrirEditarPaciente(${p.id_paciente})">
            <i class="fa-solid fa-pen"></i>
          </button>

          <button class="btn-delete" onclick="eliminarPaciente(${p.id_paciente})">
            <i class="fa-solid fa-trash"></i>
            </button>
        </td>
      </tr>
    `);

    renderTableRows(tbody, 8, rows);

  } catch (e) {
    tbody.innerHTML = `<tr><td colspan="8" class="empty-row">⚠ No se pudo conectar con la API: ${e.message}</td></tr>`;
  }
}
async function eliminarPaciente(id) {
  if (!confirm("¿Seguro que deseas eliminar este paciente?")) return;

  try {
    await apiFetch('DELETE', `/pacientes/${id}`);
    showToast("Paciente eliminado", "success");
    cargarPacientes();
  } catch (e) {
    showToast(`Error al eliminar: ${e.message}`, "error");
  }
}
async function abrirEditarPaciente(id) {
  try {
    const p = await apiFetch('GET', `/pacientes/${id}`);

    document.getElementById('edit-pac-id').value = p.id_paciente;
    document.getElementById('edit-pac-nombre').value = p.nombre;
    document.getElementById('edit-pac-apellido').value = p.apellido;
    document.getElementById('edit-pac-fecha_nacimiento').value = p.fecha_nacimiento;
    document.getElementById('edit-pac-telefono').value = p.telefono;
    document.getElementById('edit-pac-correo').value = p.correo;
    document.getElementById('edit-pac-direccion').value = p.direccion;

    toggleForm('form-editar-paciente');

  } catch (e) {
    showToast(`Error al cargar datos: ${e.message}`, "error");
  }
}

async function actualizarPaciente() {
  const id = document.getElementById('edit-pac-id').value;

  const body = {
    nombre: document.getElementById('edit-pac-nombre').value.trim(),
    apellido: document.getElementById('edit-pac-apellido').value.trim(),
    fecha_nacimiento: document.getElementById('edit-pac-fecha_nacimiento').value,
    telefono: document.getElementById('edit-pac-telefono').value.trim(),
    correo: document.getElementById('edit-pac-correo').value.trim(),
    direccion: document.getElementById('edit-pac-direccion').value.trim()
  };

  try {
    await apiFetch('PUT', `/pacientes/${id}`, body);
    showToast("Paciente actualizado", "success");
    toggleForm('form-editar-paciente');
    cargarPacientes();
  } catch (e) {
    showToast(`Error al actualizar: ${e.message}`, "error");
  }
}


async function crearPaciente() {
  const body = {
    nombre:           document.getElementById('pac-nombre').value.trim(),
    apellido:         document.getElementById('pac-apellido').value.trim(),
    fecha_nacimiento: document.getElementById('pac-fecha_nacimiento').value,
    telefono:         document.getElementById('pac-telefono').value.trim(),
    correo:           document.getElementById('pac-correo').value.trim(),
    direccion: document.getElementById('pac-direccion').value.trim()
  };

  if (!body.nombre || !body.apellido || !body.fecha_nacimiento) {
    showToast('Nombre, apellido y fecha de nacimiento son obligatorios', 'error');
    return;
  }

  try {
    await apiFetch('POST', '/pacientes', body);
    showToast('Paciente registrado correctamente', 'success');
    toggleForm('form-paciente');
    ['pac-nombre','pac-apellido','pac-fecha_nacimiento','pac-telefono','pac-correo','pac-direccion']
      .forEach(id => { const el = document.getElementById(id); if (el) el.value = ''; });
    cargarPacientes();
  } catch (e) {
    showToast(`Error al guardar: ${e.message}`, 'error');
  }
}

/* ==========================================
   MÉDICOS
   ========================================== */

async function cargarMedicos() {
  const tbody = document.querySelector('#tabla-medicos tbody');
  tbody.innerHTML = `
    <tr><td colspan="6" class="empty-row">Cargando...</td></tr>
  `;

  try {
    const data = await apiFetch('GET', '/medicos');

    const rows = data.map((m, i) => `
      <tr>
        <td>${m.id_medico}</td>
        <td>${m.nombre}</td>
        <td>${m.especialidad}</td>
        <td>${m.telefono}</td>
        <td>${m.correo}</td>

        <td class="acciones">
          <button class="btn-edit" onclick="abrirEditarMedico(${m.id_medico})">
            <i class="fa-solid fa-pen"></i>
          </button>

          <button class="btn-delete" onclick="eliminarMedico(${m.id_medico})">
            <i class="fa-solid fa-trash"></i>
          </button>
        </td>
      </tr>
    `).join('');

    tbody.innerHTML = rows || `
      <tr><td colspan="6" class="empty-row">Sin registros encontrados</td></tr>
    `;

  } catch (e) {
    tbody.innerHTML = `
      <tr><td colspan="6" class="empty-row">Error: ${e.message}</td></tr>
    `;
  }
}



async function crearMedico() {
  const body = {
    nombre:       document.getElementById('med-nombre').value.trim(),
    especialidad: document.getElementById('med-especialidad').value.trim(),
    telefono:     document.getElementById('med-telefono').value.trim(),
    correo:       document.getElementById('med-correo').value.trim()
  };

  if (!body.nombre || !body.especialidad || !body.telefono || !body.correo) {
    showToast('Todos los campos son obligatorios', 'error');
    return;
  }

  try {
    await apiFetch('POST', '/medicos', body);
    showToast('Médico registrado correctamente', 'success');
    toggleForm('form-medico');

    ['med-nombre','med-especialidad','med-telefono','med-correo']
      .forEach(id => document.getElementById(id).value = '');

    cargarMedicos();
  } catch (e) {
    showToast(`Error al guardar: ${e.message}`, 'error');
  }
}
async function eliminarMedico(id) {
  if (!confirm("¿Seguro que deseas eliminar este médico?")) return;

  try {
    await apiFetch('DELETE', `/medicos/${id}`);
    showToast("Médico eliminado", "success");
    cargarMedicos();
  } catch (e) {
    showToast(`Error al eliminar: ${e.message}`, "error");
  }
}
async function abrirEditarMedico(id) {
  try {
    const m = await apiFetch('GET', `/medicos/${id}`);

    document.getElementById('edit-med-id').value = m.id_medico;
    document.getElementById('edit-med-nombre').value = m.nombre;
    document.getElementById('edit-med-especialidad').value = m.especialidad;
    document.getElementById('edit-med-telefono').value = m.telefono;
    document.getElementById('edit-med-correo').value = m.correo;

    toggleForm('form-editar-medico');

  } catch (e) {
    showToast(`Error al cargar datos: ${e.message}`, "error");
  }
}

async function actualizarMedico() {
  const id = document.getElementById('edit-med-id').value;

  const body = {
    nombre:       document.getElementById('edit-med-nombre').value.trim(),
    especialidad: document.getElementById('edit-med-especialidad').value.trim(),
    telefono:     document.getElementById('edit-med-telefono').value.trim(),
    correo:       document.getElementById('edit-med-correo').value.trim()
  };

  try {
    await apiFetch('PUT', `/medicos/${id}`, body);
    showToast("Médico actualizado", "success");
    toggleForm('form-editar-medico');
    cargarMedicos();
  } catch (e) {
    showToast(`Error al actualizar: ${e.message}`, "error");
  }
}



/* ==========================================
   CITAS
   ========================================== */

async function cargarCitas() {
  const tbody = document.querySelector('#tabla-citas tbody');
  tbody.innerHTML = `<tr><td colspan="7" class="empty-row"><i class="fa-solid fa-spinner fa-spin"></i> Cargando...</td></tr>`;

  try {
    const data = await apiFetch('GET', '/citas');
    const rows = (data || []).map((c, i) => `
      <tr>
        <td>${c.id_cita ?? i + 1}</td>
        <td>${c.id_paciente ?? '—'}</td>
        <td>${c.id_medico ?? '—'}</td>
        <td>${c.fecha_cita ?? '—'}</td>
        <td>${c.hora_cita ?? '—'}</td>
        <td>${c.estado ?? 'Pendiente'}</td>

        <td class="acciones">
          <button class="btn-edit" onclick="abrirEditarCita(${c.id_cita})">
            <i class="fa-solid fa-pen"></i>
          </button>

          <button class="btn-delete" onclick="eliminarCita(${c.id_cita})">
            <i class="fa-solid fa-trash"></i>
          </button>
        </td>
      </tr>
    `);

    renderTableRows(tbody, 7, rows);

  } catch (e) {
    tbody.innerHTML = `<tr><td colspan="7" class="empty-row">⚠ No se pudo conectar con la API: ${e.message}</td></tr>`;
  }
}


async function crearCita() {
  const body = {
    id_paciente: parseInt(document.getElementById('cita-id_paciente').value) || null,
    id_medico:   parseInt(document.getElementById('cita-id_medico').value) || null,
    fecha_cita:  document.getElementById('cita-fecha_cita').value,
    hora_cita: document.getElementById('cita-hora_cita').value,
    estado:      document.getElementById('cita-estado').value
  };

  if (!body.id_paciente || !body.id_medico || !body.fecha_cita || !body.hora_cita) {
    showToast('Todos los campos son obligatorios', 'error');
    return;
  }

  try {
    await apiFetch('POST', '/citas', body);
    showToast('Cita programada correctamente', 'success');
    toggleForm('form-cita');

    ['cita-id_paciente','cita-id_medico','cita-fecha_cita','cita-hora_cita','cita-estado']
      .forEach(id => document.getElementById(id).value = '');

    cargarCitas();
  } catch (e) {
    showToast(`Error al guardar: ${e.message}`, 'error');
  }
}
async function abrirEditarCita(id) {
  try {
    const c = await apiFetch('GET', `/citas/${id}`);

    document.getElementById('edit-cita-id').value = c.id_cita;
    document.getElementById('edit-cita-id_paciente').value = c.id_paciente;
    document.getElementById('edit-cita-id_medico').value = c.id_medico;
    document.getElementById('edit-cita-fecha_cita').value = c.fecha_cita;
    document.getElementById('edit-cita-hora_cita').value = c.hora_cita;
    document.getElementById('edit-cita-estado').value = c.estado;

    toggleForm('form-editar-cita');

  } catch (e) {
    showToast(`Error al cargar datos: ${e.message}`, "error");
  }
}

async function actualizarCita() {
  const id = document.getElementById('edit-cita-id').value;

  const body = {
    id_paciente: parseInt(document.getElementById('edit-cita-id_paciente').value),
    id_medico:   parseInt(document.getElementById('edit-cita-id_medico').value),
    fecha_cita:  document.getElementById('edit-cita-fecha_cita').value,
    hora_cita:   document.getElementById('edit-cita-hora_cita').value,
    estado:      document.getElementById('edit-cita-estado').value
  };

  try {
    await apiFetch('PUT', `/citas/${id}`, body);
    showToast("Cita actualizada", "success");
    toggleForm('form-editar-cita');
    cargarCitas();
  } catch (e) {
    showToast(`Error al actualizar: ${e.message}`, "error");
  }
}
async function eliminarCita(id) {
  if (!confirm("¿Seguro que deseas eliminar esta cita?")) return;

  try {
    await apiFetch('DELETE', `/citas/${id}`);
    showToast("Cita eliminada", "success");
    cargarCitas();
  } catch (e) {
    showToast(`Error al eliminar: ${e.message}`, "error");
  }
}



/* ==========================================
   HISTORIAL
   ========================================== */

async function cargarHistorial() {
  const tbody = document.querySelector('#tabla-historial tbody');
  tbody.innerHTML = `<tr><td colspan="6" class="empty-row"><i class="fa-solid fa-spinner fa-spin"></i> Cargando...</td></tr>`;

  try {
    const data = await apiFetch('GET', '/historiales');
    const rows = (data || []).map((h, i) => `
      <tr>
        <td>${h.id_historial ?? i + 1}</td>
        <td>${h.id_paciente ?? '—'}</td>
        <td>${h.diagnostico ?? '—'}</td>
        <td>${h.tratamiento ?? '—'}</td>
        <td>${h.fecha ?? '—'}</td>

        <td class="acciones">
          <button class="btn-edit" onclick="abrirEditarHistorial(${h.id_historial})">
            <i class="fa-solid fa-pen"></i>
          </button>

          <button class="btn-delete" onclick="eliminarHistorial(${h.id_historial})">
            <i class="fa-solid fa-trash"></i>
          </button>
        </td>
      </tr>
    `);

    renderTableRows(tbody, 6, rows);

  } catch (e) {
    tbody.innerHTML = `<tr><td colspan="6" class="empty-row">⚠ No se pudo conectar con la API: ${e.message}</td></tr>`;
  }
}

async function abrirEditarHistorial(id) {
  try {
    const h = await apiFetch('GET', `/historiales/${id}`);

    document.getElementById('edit-hist-id').value = h.id_historial;
    document.getElementById('edit-hist-id_paciente').value = h.id_paciente;
    document.getElementById('edit-hist-fecha').value = h.fecha;
    document.getElementById('edit-hist-diagnostico').value = h.diagnostico;
    document.getElementById('edit-hist-tratamiento').value = h.tratamiento;

    toggleForm('form-editar-historial');

  } catch (e) {
    showToast(`Error al cargar datos: ${e.message}`, "error");
  }
}

async function actualizarHistorial() {
  const id = document.getElementById('edit-hist-id').value;

  const body = {
    id_paciente: parseInt(document.getElementById('edit-hist-id_paciente').value),
    fecha:       document.getElementById('edit-hist-fecha').value,
    diagnostico: document.getElementById('edit-hist-diagnostico').value,
    tratamiento: document.getElementById('edit-hist-tratamiento').value
  };

  try {
    await apiFetch('PUT', `/historiales/${id}`, body);
    showToast("Historial actualizado", "success");
    toggleForm('form-editar-historial');
    cargarHistorial();
  } catch (e) {
    showToast(`Error al actualizar: ${e.message}`, "error");
  }
}


async function eliminarHistorial(id) {
  if (!confirm("¿Seguro que deseas eliminar este registro?")) return;

  try {
    await apiFetch('DELETE', `/historiales/${id}`);
    showToast("Historial eliminado", "success");
    cargarHistorial();
  } catch (e) {
    showToast(`Error al eliminar: ${e.message}`, "error");
  }
}



async function crearHistorial() {
  const body = {
    id_paciente: parseInt(document.getElementById('hist-id_paciente').value) || null,
    diagnostico: document.getElementById('hist-diagnostico').value.trim(),
    tratamiento: document.getElementById('hist-tratamiento').value.trim(),
    fecha:       document.getElementById('hist-fecha').value
  };

  if (!body.id_paciente || !body.diagnostico || !body.tratamiento || !body.fecha) {
    showToast('Todos los campos son obligatorios', 'error');
    return;
  }

  try {
    await apiFetch('POST', '/historiales', body);
    showToast('Historial registrado correctamente', 'success');
    toggleForm('form-historial');

    ['hist-id_paciente','hist-diagnostico','hist-tratamiento','hist-fecha']
      .forEach(id => document.getElementById(id).value = '');

    cargarHistorial();
  } catch (e) {
    showToast(`Error al guardar: ${e.message}`, 'error');
  }
}


/* ==========================================
   MEDICAMENTOS
   ========================================== */

async function cargarMedicamentos() {
  const tbody = document.querySelector('#tabla-medicamentos tbody');
  tbody.innerHTML = `<tr><td colspan="6" class="empty-row"><i class="fa-solid fa-spinner fa-spin"></i> Cargando...</td></tr>`;

  try {
    const data = await apiFetch('GET', '/medicamentos');

    const rows = (data || []).map((m, i) => `
      <tr>
        <td>${m.id_medicamento}</td>
        <td><strong>${m.nombre || '—'}</strong></td>
        <td>${m.dosis || '—'}</td>
        <td>${m.frecuencia || '—'}</td>
        <td>${estadoBadge(m.estado)}</td>
        <td class="acciones">
          <button class="btn-edit" onclick="abrirEditarMedicamento(${m.id_medicamento})">
            <i class="fa-solid fa-pen"></i>
          </button>
          <button class="btn-delete" onclick="eliminarMedicamento(${m.id_medicamento})">
            <i class="fa-solid fa-trash"></i>
          </button>
        </td>
      </tr>
    `);

    renderTableRows(tbody, 6, rows);

  } catch (e) {
    tbody.innerHTML = `<tr><td colspan="6" class="empty-row">⚠ No se pudo conectar con la API: ${e.message}</td></tr>`;
  }
}
async function eliminarMedicamento(id) {
  if (!confirm("¿Eliminar este medicamento?")) return;

  try {
    await apiFetch("DELETE", `/medicamentos/${id}`);
    showToast("Medicamento eliminado", "success");
    cargarMedicamentos();
  } catch (e) {
    showToast(`Error al eliminar: ${e.message}`, "error");
  }
}
async function abrirEditarMedicamento(id) {
  try {
    const m = await apiFetch("GET", `/medicamentos/${id}`);

    toggleForm("form-medicamento-edit");

    document.getElementById("med2-edit-id").value = m.id_medicamento;
    document.getElementById("med2-edit-nombre").value = m.nombre;
    document.getElementById("med2-edit-id_paciente").value = m.id_paciente;
    document.getElementById("med2-edit-dosis").value = m.dosis;
    document.getElementById("med2-edit-frecuencia").value = m.frecuencia;
    document.getElementById("med2-edit-estado").value = m.estado;

  } catch (e) {
    showToast(`Error al cargar datos: ${e.message}`, "error");
  }
}


async function actualizarMedicamento() {
  try {
    const id = document.getElementById("med2-edit-id").value;

    const data = {
      nombre: document.getElementById("med2-edit-nombre").value,
      id_paciente: parseInt(document.getElementById("med2-edit-id_paciente").value),
      dosis: document.getElementById("med2-edit-dosis").value,
      frecuencia: document.getElementById("med2-edit-frecuencia").value,
      estado: document.getElementById("med2-edit-estado").value,
    
    };

    await apiFetch("PUT", `/medicamentos/${id}`, data);

    toggleForm("form-medicamento-edit");
    cargarMedicamentos();
    showToast("Medicamento actualizado", "success");

  } catch (e) {
    showToast(`Error: ${e.message}`, "error");
  }
}



async function crearMedicamento() {
  const body = {
    id_paciente: parseInt(document.getElementById('med2-id_paciente').value),
    nombre:      document.getElementById('med2-nombre').value,
    dosis:       document.getElementById('med2-dosis').value,
    frecuencia:  document.getElementById('med2-frecuencia').value,
    estado:      document.getElementById('med2-estado').value
  };

  if (!body.id_paciente || !body.nombre || !body.dosis || !body.frecuencia) {
    showToast("Todos los campos son obligatorios", "error");
    return;
  }

  try {
    await apiFetch("POST", "/medicamentos", body);
    showToast("Medicamento registrado", "success");
    toggleForm("form-medicamento");

    ['med2-id_paciente','med2-nombre','med2-dosis','med2-frecuencia','med2-estado']
      .forEach(id => document.getElementById(id).value = "");

    cargarMedicamentos();

  } catch (e) {
    showToast(`Error al guardar: ${e.message}`, "error");
  }
}


/* ==========================================
   RESULTADOS DE LABORATORIO
   ========================================== */

async function cargarResultados() {
  const resultados = await apiFetch("GET", "/resultados");

  const tbody = document.querySelector("#tabla-resultados tbody");
  tbody.innerHTML = "";

  resultados.forEach(r => {
    tbody.innerHTML += `
      <tr>
        <td>${r.id_resultado}</td>
        <td>${r.id_paciente}</td>
        <td>${r.prueba}</td>
        <td>${r.valor}</td>
        <td>${r.estado}</td>
        <td>${r.fecha}</td>
        <td>
          <button onclick="abrirEditarResultado(${r.id_resultado})">✏️</button>
          <button onclick="eliminarResultado(${r.id_resultado})">🗑️</button>
        </td>
      </tr>
    `;
  });
}
async function abrirEditarResultado(id) {
  const r = await apiFetch("GET", `/resultados/${id}`);

  toggleForm("form-resultado-edit");

  document.getElementById("res-edit-id").value = r.id_resultado;
  document.getElementById("res-edit-id_paciente").value = r.id_paciente;
  document.getElementById("res-edit-prueba").value = r.prueba;
  document.getElementById("res-edit-valor").value = r.valor;
  document.getElementById("res-edit-estado").value = r.estado;
  document.getElementById("res-edit-fecha").value = r.fecha;
}
async function actualizarResultado() {
  const id = document.getElementById("res-edit-id").value;

  const data = {
    id_paciente: parseInt(document.getElementById("res-edit-id_paciente").value),
    prueba: document.getElementById("res-edit-prueba").value,
    valor: document.getElementById("res-edit-valor").value,
    estado: document.getElementById("res-edit-estado").value,
    fecha: document.getElementById("res-edit-fecha").value
  };

  await apiFetch("PUT", `/resultados/${id}`, data);

  toggleForm("form-resultado-edit");
  cargarResultados();
  showToast("Resultado actualizado", "success");
}
async function eliminarResultado(id) {
  if (!confirm("¿Eliminar resultado?")) return;

  await apiFetch("DELETE", `/resultados/${id}`);

  cargarResultados();
  showToast("Resultado eliminado", "success");
}


async function crearResultado() {
  try {
    const data = {
      id_paciente: parseInt(document.getElementById("res-id_paciente").value),
      prueba: document.getElementById("res-prueba").value,
      valor: document.getElementById("res-valor").value,
      estado: document.getElementById("res-estado").value,
      fecha: document.getElementById("res-fecha").value
    };

    await apiFetch("POST", "/resultados", data);

    toggleForm("form-resultado");
    cargarResultados();
    showToast("Resultado guardado", "success");

  } catch (e) {
    showToast(`Error: ${e.message}`, "error");
  }
}
async function generarExpediente(idPaciente) {
  const expediente = await apiFetch("GET", `/expediente/${idPaciente}`);

  console.log(expediente);

  // Aquí puedes mostrarlo en pantalla:
  mostrarExpediente(expediente);
}
function mostrarExpediente(exp) {
  const cont = document.getElementById("expediente-container");

  cont.innerHTML = `
    <h2>Expediente del Paciente</h2>

    <h3>Datos del Paciente</h3>
    <pre>${JSON.stringify(exp.paciente, null, 2)}</pre>

    <h3>Citas</h3>
    <pre>${JSON.stringify(exp.citas, null, 2)}</pre>

    <h3>Historial Clínico</h3>
    <pre>${JSON.stringify(exp.historial, null, 2)}</pre>

    <h3>Medicamentos</h3>
    <pre>${JSON.stringify(exp.medicamentos, null, 2)}</pre>

    <h3>Resultados de Laboratorio</h3>
    <pre>${JSON.stringify(exp.resultados, null, 2)}</pre>
  `;
}


/* ==========================================
   CARGA DE SELECTS PARA PACIENTES / MÉDICOS
   ========================================== */

async function cargarSelects() {
  try {
    const pacientes = await apiFetch('GET', '/pacientes');
    const medicos   = await apiFetch('GET', '/medicos');

    const pacSelects = [
      'cita-id_paciente', 'cita-edit-id_paciente',
      'hist-id_paciente', 'hist-edit-id_paciente',
      'res-id_paciente',  'res-edit-id_paciente'
    ];

    const medSelects = [
      'cita-id_medico', 'cita-edit-id_medico'
    ];

    pacSelects.forEach(id => {
      const sel = document.getElementById(id);
      if (!sel) return;
      sel.innerHTML = '<option value="">Seleccione...</option>';
      (pacientes || []).forEach(p => {
        sel.innerHTML += `<option value="${p.id_paciente ?? p.id}">${p.nombre} ${p.apellido ?? ''}</option>`;
      });
    });

    medSelects.forEach(id => {
      const sel = document.getElementById(id);
      if (!sel) return;
      sel.innerHTML = '<option value="">Seleccione...</option>';
      (medicos || []).forEach(m => {
        sel.innerHTML += `<option value="${m.id_medico ?? m.id}">${m.nombre}</option>`;
      });
    });

  } catch (e) {
    console.error('Error cargando selects:', e);
  }
}

/* ==========================================
   INICIALIZACIÓN
   ========================================== */

document.addEventListener('DOMContentLoaded', () => {
  setCurrentDate();

  document.querySelectorAll('.nav-item[data-section]').forEach(item => {
    item.addEventListener('click', e => {
      e.preventDefault();
      navigate(item.dataset.section);
    });
  });

  document.getElementById('menuToggle').addEventListener('click', () => {
    document.getElementById('sidebar').classList.toggle('open');
  });

  loadDashboard();
});
