console.log("🔥 SIDEBAR REAL CARGADO");
export default function Sidebar() {
  return (
    <div style={{
      width: "250px",
      height: "100vh",
      background: "#1e3a8a",
      color: "white",
      padding: "20px"
    }}>
      <h2>🏥 Clínica</h2>

      <ul style={{ listStyle: "none", padding: 0 }}>
        <li>Dashboard</li>
        <li>Pacientes</li>
        <li>Médicos</li>
        <li>Citas</li>
        <li>Historial</li>
        <li>Medicamentos</li>
        <li>Resultados</li>
      </ul>
    </div>
  );
}