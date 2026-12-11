const API_URL = 'http://127.0.0.1:8000';

const ApiClient = {
  async prever(cedula) {
    const resposta = await fetch(`${API_URL}/predicoes/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(cedula)
    });
    if (!resposta.ok) throw new Error(`A API recusou os dados (${resposta.status}).`);
    return resposta.json();
  }
};
