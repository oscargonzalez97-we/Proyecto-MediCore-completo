import { useEffect, useState } from "react";
import { getPacientes } from "../services/api";

export default function Pacientes() {
  const [pacientes, setPacientes] = useState([]);

  useEffect(() => {
    getPacientes().then(data => setPacientes(data));
  }, []);

  return (
    <div>
      <h1>Pacientes</h1>

      <ul>
        {pacientes.map((p, i) => (
          <li key={i}>{p.nombre}</li>
        ))}
      </ul>
    </div>
  );
}