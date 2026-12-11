const EXEMPLOS = {
  autentica: { variancia: 5.1302, assimetria: 8.6703, curtose: -2.8913, entropia: -1.5086 },
  falsa: { variancia: -6.3364, assimetria: 9.2848, curtose: 0.014275, entropia: -6.7844 }
};

const form = document.getElementById('form');
const saida = document.getElementById('resultado');

function mostrar(texto, estado) {
  saida.textContent = texto;
  saida.className = estado;
}

document.querySelectorAll('[data-exemplo]').forEach((botao) => {
  botao.addEventListener('click', () => {
    Object.entries(EXEMPLOS[botao.dataset.exemplo]).forEach(([nome, valor]) => {
      form.elements[nome].value = valor;
    });
    mostrar('', '');
  });
});

form.addEventListener('submit', async (evento) => {
  evento.preventDefault();
  const cedula = Object.fromEntries(
    [...new FormData(form)].map(([nome, valor]) => [nome, Number(valor)])
  );
  try {
    const { classe, resultado } = await ApiClient.prever(cedula);
    mostrar(`Cédula ${resultado.toLowerCase()}`, classe === 0 ? 'ok' : 'falsa');
  } catch (erro) {
    mostrar(`${erro.message} Confira se a API está rodando.`, 'falsa');
  }
});
