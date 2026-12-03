// Clínica Exemplo — VERSÃO COM BARREIRAS — pagamento.
// Barreiras de propósito: contagem regressiva que pressiona (R3) e
// código do boleto que some em 3 segundos (O6). O parcelado não mostra o total (A3).
'use strict';

const DURACAO_DA_OFERTA_S = 299;
const TEMPO_DO_BOLETO_MS = 3000;
const CODIGO_DO_BOLETO = '23793.38128 60000.000003 00000.000400 1 99990000015000';

const cronometro = document.getElementById('oferta');
const formulario = document.getElementById('form');
const mensagem = document.getElementById('msg');

// A "oferta" recomeça sozinha quando chega a zero
let restante = DURACAO_DA_OFERTA_S;
setInterval(() => {
  restante = restante > 0 ? restante - 1 : DURACAO_DA_OFERTA_S;
  cronometro.textContent = `${String(Math.floor(restante / 60)).padStart(2, '0')}:${String(restante % 60).padStart(2, '0')}`;
}, 1000);

formulario.addEventListener('submit', (evento) => {
  evento.preventDefault();
  if (!formulario.querySelector('input[name=forma]:checked')) {
    mensagem.textContent = 'Selecione uma opção.';
    return;
  }
  mensagem.textContent = `Boleto gerado: ${CODIGO_DO_BOLETO}`;
  setTimeout(() => { mensagem.textContent = ''; }, TEMPO_DO_BOLETO_MS);
});
