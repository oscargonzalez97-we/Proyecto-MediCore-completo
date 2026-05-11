const API = "http://127.0.0.1:8000";

// ==========================
// LOGIN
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
            alert(data.detail || "Credenciales incorrectas");
            return;
        }

        // Guardar datos
        localStorage.setItem("token", data.token);
        localStorage.setItem("nombre", data.nombre);
        localStorage.setItem("rol", rol);

        redirectByRole();

    } catch (err) {
        alert("Error de conexión con el servidor");
    }
}

// ==========================
// REDIRECCIÓN POR ROL
// ==========================
function redirectByRole() {
    const rol = localStorage.getItem("rol");

    if (rol === "admin") window.location.href = "index.html";
    if (rol === "medico") window.location.href = "dashboard_medico.html";
    if (rol === "paciente") window.location.href = "dashboard_paciente.html";
}

// ==========================
// PROTEGER PÁGINAS
// ==========================
function requireRole(roles) {
    const rol = localStorage.getItem("rol");
    if (!rol || !roles.includes(rol)) {
        window.location.href = "login.html";
    }
}

// ==========================
// LOGOUT
// ==========================
function logout() {
    localStorage.clear();
    window.location.href = "login.html";
}
