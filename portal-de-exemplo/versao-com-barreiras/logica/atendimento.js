// Clínica Exemplo — VERSÃO COM BARREIRAS — atendimento.
// Barreiras de propósito: o robô só entende frases exatas, responde com emoji
// e nunca passa a conversa para uma pessoa (perfil Comunicação social).
'use strict';

const RESPOSTAS_CONHECIDAS = {
  '2ª via': 'Acesse Wallet > 2ª via 😉',
  'reembolso': 'Para reembolso, acesse Care Center > Solicitações > Reembolso 📄✨',
  'rede credenciada': 'Consulte a rede credenciada no nosso app 📱',
};
const RESPOSTA_PADRAO = 'Hmm, não entendi 🤔 Pode reformular?';

const conversa = document.getElementById('chat');
const formulario = document.getElementById('form');
const campoTexto = document.getElementById('texto');

function escrever(classe, texto) {
  const balao = document.createElement('p');
  balao.className = `msg ${classe}`;
  balao.textContent = texto;
  conversa.append(balao);
  conversa.scrollTop = conversa.scrollHeight;
}

function responder(texto) {
  escrever('eu', texto);
  escrever('bot', RESPOSTAS_CONHECIDAS[texto.toLowerCase()] || RESPOSTA_PADRAO);
}

document.querySelectorAll('[data-frase]').forEach((botao) => {
  botao.addEventListener('click', () => responder(botao.dataset.frase));
});
formulario.addEventListener('submit', (evento) => {
  evento.preventDefault();
  const texto = campoTexto.value.trim();
  if (!texto) return;
  campoTexto.value = '';
  responder(texto);
});
