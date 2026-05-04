const URL = "http://127.0.0.1:8000";

export const getPacientes = async () => {
  const res = await fetch(`${URL}/pacientes`);
  return res.json();
};

export const crearPaciente = async (data) => {
  const res = await fetch(`${URL}/pacientes`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(data),
  });
  return res.json();
};