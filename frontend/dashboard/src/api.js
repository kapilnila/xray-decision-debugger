const API_BASE = "http://127.0.0.1:8000";

export async function runExecution() {
  const res = await fetch(`${API_BASE}/execute`, {
    method: "POST",
  });
  return res.json();
}
