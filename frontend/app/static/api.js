const BASE_URL = 'http://localhost:8000/api';

export async function get(endpoint) {
    const res = await fetch(`${BASE_URL}${endpoint}`);
    if (!res.ok) throw new Error(`Errore HTTP: ${res.status}`);
    return res.json();
}