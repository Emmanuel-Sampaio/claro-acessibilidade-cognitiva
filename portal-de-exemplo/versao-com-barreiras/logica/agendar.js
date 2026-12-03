// Clínica Exemplo — VERSÃO COM BARREIRAS — marcar consulta.
// Barreiras de propósito: 17 campos numa tela (L2), sessão de 3 min que apaga tudo (R1, R4, A6),
// erro genérico (O2), erro só pela cor da borda (O3) e confirmação que some (O6).
'use strict';

const DURACAO_DA_SESSAO_S = 180;
const TEMPO_DA_CONFIRMACAO_MS = 3000;
const OBRIGATORIOS = ['nome', 'cpf', 'nasc', 'tel', 'email', 'email2', 'esp', 'unidade', 'data', 'hora', 'conv', 'cart', 'cep', 'end', 'cid', 'captcha'];
const FORMATO_DO_CPF = /^\d{3}\.\d{3}\.\d{3}-\d{2}$/;

const formulario = document.getElementById('form');
const relogio = document.getElementById('timer');
const erroGeral = document.getElementById('erro-geral');
const confirmacao = document.getElementById('sucesso');
const campo = (id) => document.getElementById(id);

// Sessão: quando acaba, o formulário é apagado sem aviso e a contagem recomeça
let restante = DURACAO_DA_SESSAO_S;
setInterval(() => {
  restante -= 1;
  const minutos = String(Math.floor(restante / 60)).padStart(2, '0');
  const segundos = String(restante % 60).padStart(2, '0');
  relogio.textContent = `Sessão expira em ${minutos}:${segundos}`;
  if (restante <= 0) {
    formulario.reset();
    restante = DURACAO_DA_SESSAO_S;
  }
}, 1000);

function marcarInvalido(id) { campo(id).classList.add('invalido'); }

formulario.addEventListener('submit', (evento) => {
  evento.preventDefault();
  formulario.querySelectorAll('.invalido').forEach((c) => c.classList.remove('invalido'));

  const invalidos = OBRIGATORIOS.filter((id) => !campo(id).value.trim());
  if (!FORMATO_DO_CPF.test(campo('cpf').value)) invalidos.push('cpf');
  if (campo('email').value !== campo('email2').value) invalidos.push('email2');
  if (campo('captcha').value.trim() !== '12') invalidos.push('captcha');

  if (invalidos.length) {
    invalidos.forEach(marcarInvalido);
    erroGeral.textContent = 'Erro 422: dados inválidos.'; // não diz qual campo nem como corrigir
    return;
  }
  erroGeral.textContent = '';
  confirmacao.textContent = 'Solicitação registrada. Protocolo 48213-AG. Redirecionando...';
  setTimeout(() => {
    confirmacao.textContent = '';
    formulario.reset();
  }, TEMPO_DA_CONFIRMACAO_MS);
});
