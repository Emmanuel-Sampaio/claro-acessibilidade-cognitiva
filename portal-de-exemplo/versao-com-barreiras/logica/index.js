// Clínica Exemplo — VERSÃO COM BARREIRAS — página inicial.
// Barreiras de propósito: coisas que mudam sozinhas (L4, R3) e pop-up que interrompe (L1).
'use strict';

const TEMPO_BARRA_MS = 3000;     // barra promocional troca de texto a cada 3 s, sem pausa
const TEMPO_CARROSSEL_MS = 4000; // carrossel avança sozinho a cada 4 s
const TEMPO_POPUP_MS = 5000;     // pop-up aparece 5 s depois de abrir a página

const FRASES_DA_BARRA = [
  'Vacina da gripe 2026 já disponível nas unidades participantes*',
  'Novo app! Baixe agora e ganhe benefícios exclusivos',
  'Check-up completo com 20% OFF — só este mês',
];

const barra = document.getElementById('promo');
const slides = [...document.querySelectorAll('.slide')];
const pontos = [...document.querySelectorAll('.pontos button')];
const popup = document.getElementById('popup');
const avisoDeCookies = document.getElementById('cookie');

// Barra promocional
let fraseAtual = 0;
setInterval(() => {
  fraseAtual = (fraseAtual + 1) % FRASES_DA_BARRA.length;
  barra.textContent = FRASES_DA_BARRA[fraseAtual];
}, TEMPO_BARRA_MS);

// Carrossel
let slideAtual = 0;
function mostrarSlide(n) {
  slideAtual = n;
  slides.forEach((slide, i) => slide.classList.toggle('ativo', i === n));
  pontos.forEach((ponto, i) => ponto.classList.toggle('ativo', i === n));
}
pontos.forEach((ponto, i) => ponto.addEventListener('click', () => mostrarSlide(i)));
setInterval(() => mostrarSlide((slideAtual + 1) % slides.length), TEMPO_CARROSSEL_MS);

// Pop-up promocional e aviso de cookies
setTimeout(() => { popup.hidden = false; }, TEMPO_POPUP_MS);
popup.querySelector('.fechar').addEventListener('click', () => { popup.hidden = true; });
document.getElementById('aceitar').addEventListener('click', () => { avisoDeCookies.hidden = true; });
