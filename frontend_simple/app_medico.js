/* ==========================================
   MEDICORE — Panel Médico
   app_medico.js
   ========================================== */

const API = "http://127.0.0.1:8000";

/* ==========================================
   UTILIDADES
   ========================================== */

async function apiFetch(method, endpoint, body = null) {
    const opts = {
        method,
        headers: {
            "Content-Type": "application/json",
            "Authorization": "Bearer " + localStorage.getItem("token")
        }
    };
    if (body) opts.body = JSON.stringify(body);

    const res = await fetch(`${API}${endpoint}`, opts);
    if (!res.ok) {
        const err = await res.json().catch(() => ({}));
        throw new Error(err.detail || `Error ${res.status}`);
    }
    return await res.json();
}

function renderTableRows(tbody, colCount, rows) {
    if (!rows || rows.length === 0) {
        tbody.innerHTML = `<tr><td colspan="${colCount}" class="empty-row">Sin registros</td></tr>`;
        return;
    }
    tbody.innerHTML = rows.join("");
}

function logout() {
    localStorage.clear();
    window.location.href = "login.html";
}

/* ==========================================
   NAVEGACIÓN
   ========================================== */

function navigate(sectionId) {
    document.querySelectorAll(".section").forEach(s => s.classList.remove("active"));
    document.querySelectorAll(".nav-item").forEach(n => n.classList.remove("active"));

    const section = document.getElementById(`section-${sectionId}`);
    if (section) section.classList.add("active");

    const navItem = document.querySelector(`.nav-item[data-section="${sectionId}"]`);
    if (navItem) navItem.classList.add("active");

    const titleEl = document.getElementById("topbarTitle");
    if (titleEl) titleEl.textContent = sectionId.toUpperCase();

    if (sectionId === "citas") cargarCitas();
    if (sectionId === "pacientes") cargarPacientes();
    if (sectionId === "historial") cargarHistorial();
    if (sectionId === "resultados") cargarResultados();
    if (sectionId === "medicamentos") cargarMedicamentos();
}

/* ==========================================
   CITAS (solo lectura)
   ========================================== */

async function cargarCitas() {
    const tbody = document.querySelector("#tabla-citas tbody");
    tbody.innerHTML = `<tr><td colspan="6">Cargando...</td></tr>`;

    try {
        const data = await apiFetch("GET", "/citas");

        const rows = data.map(c => `
            <tr>
                <td>${c.id_cita}</td>
                <td>${c.id_paciente}</td>
                <td>${c.id_medico}</td>
                <td>${c.fecha_cita}</td>
                <td>${c.hora_cita}</td>
                <td>${c.estado}</td>
            </tr>
        `);

        renderTableRows(tbody, 6, rows);

    } catch (e) {
        tbody.innerHTML = `<tr><td colspan="6">Error: ${e.message}</td></tr>`;
    }
}

/* ==========================================
   PACIENTES (solo lectura)
   ========================================== */

async function cargarPacientes() {
    const tbody = document.querySelector("#tabla-pacientes tbody");
    tbody.innerHTML = `<tr><td colspan="7">Cargando...</td></tr>`;

    try {
        const data = await apiFetch("GET", "/pacientes");

        const rows = data.map(p => `
            <tr>
                <td>${p.id_paciente}</td>
                <td>${p.nombre}</td>
                <td>${p.apellido}</td>
                <td>${p.fecha_nacimiento}</td>
                <td>${p.telefono}</td>
                <td>${p.correo}</td>
                <td>${p.direccion}</td>
            </tr>
        `);

        renderTableRows(tbody, 7, rows);

    } catch (e) {
        tbody.innerHTML = `<tr><td colspan="7">Error: ${e.message}</td></tr>`;
    }
}

/* ==========================================
   HISTORIAL (solo lectura)
   ========================================== */

async function cargarHistorial() {
    const tbody = document.querySelector("#tabla-historial tbody");
    tbody.innerHTML = `<tr><td colspan="5">Cargando...</td></tr>`;

    try {
        const data = await apiFetch("GET", "/historiales");

        const rows = data.map(h => `
            <tr>
                <td>${h.id_historial}</td>
                <td>${h.id_paciente}</td>
                <td>${h.diagnostico}</td>
                <td>${h.tratamiento}</td>
                <td>${h.fecha}</td>
            </tr>
        `);

        renderTableRows(tbody, 5, rows);

    } catch (e) {
        tbody.innerHTML = `<tr><td colspan="5">Error: ${e.message}</td></tr>`;
    }
}

/* ==========================================
   RESULTADOS (solo lectura)
   ========================================== */

async function cargarResultados() {
    const tbody = document.querySelector("#tabla-resultados tbody");
    tbody.innerHTML = `<tr><td colspan="6">Cargando...</td></tr>`;

    try {
        const data = await apiFetch("GET", "/resultados");

        const rows = data.map(r => `
            <tr>
                <td>${r.id_resultado}</td>
                <td>${r.id_paciente}</td>
                <td>${r.prueba}</td>
                <td>${r.valor}</td>
                <td>${r.estado}</td>
                <td>${r.fecha}</td>
            </tr>
        `);

        renderTableRows(tbody, 6, rows);

    } catch (e) {
        tbody.innerHTML = `<tr><td colspan="6">Error: ${e.message}</td></tr>`;
    }
}

/* ==========================================
   MEDICAMENTOS (solo lectura)
   ========================================== */

async function cargarMedicamentos() {
    const tbody = document.querySelector("#tabla-medicamentos tbody");
    tbody.innerHTML = `<tr><td colspan="5">Cargando...</td></tr>`;

    try {
        const data = await apiFetch("GET", "/medicamentos");

        const rows = data.map(m => `
            <tr>
                <td>${m.id_medicamento}</td>
                <td>${m.nombre}</td>
                <td>${m.dosis}</td>
                <td>${m.frecuencia}</td>
                <td>${m.estado}</td>
            </tr>
        `);

        renderTableRows(tbody, 5, rows);

    } catch (e) {
        tbody.innerHTML = `<tr><td colspan="5">Error: ${e.message}</td></tr>`;
    }
}
