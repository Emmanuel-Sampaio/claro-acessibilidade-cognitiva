// Clínica Exemplo — VERSÃO COM BARREIRAS — entrar.
// Barreiras de propósito: CAPTCHA de imagem (A2), colar bloqueado (A2), CPF só num formato (O2),
// erro que não explica (O2) e código que se apaga em 60 s (R1, R4).
'use strict';

const VALIDADE_DO_CODIGO_S = 60;
const CODIGO_DO_SMS = '482913';            // portal de exemplo: o "SMS" é sempre este código
const FORMATO_DO_CPF = /^\d{3}\.\d{3}\.\d{3}-\d{2}$/;
const LETRAS_DO_CAPTCHA = 'abcdefghjkmnpqrstuvwxyzABCDEFGHJKLMNPQRSTUVWXYZ23456789';

const passo1 = document.getElementById('passo1');
const passo2 = document.getElementById('passo2');
const campoCpf = document.getElementById('cpf');
const campoSenha = document.getElementById('senha');
const campoCaptcha = document.getElementById('captcha');
const imagemCaptcha = document.getElementById('captcha-img');
const campoCodigo = document.getElementById('codigo');
const relogio = document.getElementById('timer');
const erro1 = document.getElementById('erro1');
const erro2 = document.getElementById('erro2');

// ---- CAPTCHA: muda no botão de recarregar e a cada tentativa errada ----
let respostaDoCaptcha = 'x7Kp2'; // a primeira imagem, desenhada no HTML

const sortear = (min, max) => min + Math.random() * (max - min);
const inteiro = (min, max) => Math.round(sortear(min, max));

function desenharCaptcha(texto) {
  const linhas =
    `<path d="M0 ${inteiro(18, 36)} Q40 ${inteiro(4, 16)} 75 ${inteiro(24, 36)} T150 ${inteiro(14, 30)}" stroke="#b9b1a5" stroke-width="2" fill="none"/>` +
    `<path d="M0 ${inteiro(8, 20)} Q50 ${inteiro(36, 48)} 100 ${inteiro(12, 24)} T150 ${inteiro(34, 46)}" stroke="#cfc7ba" stroke-width="1.5" fill="none"/>`;
  const letras = [...texto].map((letra, i) => {
    const x = 16 + i * 24 + inteiro(-2, 2), y = inteiro(32, 39), giro = inteiro(-16, 16);
    return `<text x="${x}" y="${y}" transform="rotate(${giro} ${x} ${y})">${letra}</text>`;
  }).join('');
  const pontos = Array.from({ length: 5 }, () => `<circle cx="${inteiro(6, 144)}" cy="${inteiro(6, 46)}" r="1.5"/>`).join('');
  imagemCaptcha.innerHTML = linhas +
    `<g font-family="Georgia, serif" font-size="27" font-weight="700" fill="#5d6863">${letras}</g>` +
    `<g fill="#a09a91">${pontos}</g>`;
}

function novoCaptcha() {
  respostaDoCaptcha = Array.from({ length: 5 }, () => LETRAS_DO_CAPTCHA[Math.floor(Math.random() * LETRAS_DO_CAPTCHA.length)]).join('');
  desenharCaptcha(respostaDoCaptcha);
  campoCaptcha.value = '';
}
document.getElementById('recarregar').addEventListener('click', novoCaptcha);

// ---- Passo 1: CPF, senha e CAPTCHA ----
passo1.addEventListener('submit', (evento) => {
  evento.preventDefault();
  const tudoCerto = FORMATO_DO_CPF.test(campoCpf.value)
    && campoSenha.value.length >= 4
    && campoCaptcha.value === respostaDoCaptcha; // diferencia maiúsculas de minúsculas
  if (!tudoCerto) {
    erro1.textContent = 'Falha na autenticação (cód. 401).'; // não diz o que está errado
    novoCaptcha();
    return;
  }
  passo1.hidden = true;
  passo2.hidden = false;
  iniciarContagemDoCodigo();
});

// ---- Passo 2: código do SMS que se apaga sozinho ----
function iniciarContagemDoCodigo() {
  let restante = VALIDADE_DO_CODIGO_S;
  const contagem = setInterval(() => {
    restante -= 1;
    relogio.textContent = restante;
    if (restante <= 0) {
      clearInterval(contagem);
      campoCodigo.value = '';
      erro2.textContent = 'Token expirado.';
    }
  }, 1000);
}

passo2.addEventListener('submit', (evento) => {
  evento.preventDefault();
  if (campoCodigo.value === CODIGO_DO_SMS) location.href = 'index.html';
  else erro2.textContent = 'Token inválido.';
});
