// Clínica Exemplo — VERSÃO COM O CLARO — entrar.
// Sem CAPTCHA, colar e gerenciador de senhas funcionam (A2); CPF com ou sem pontos (O2);
// passo indicado (O1); código vale 10 minutos, não é apagado e pode ser reenviado (R1).
'use strict';

const CODIGO_DO_SMS = '482913'; // portal de exemplo: o "SMS" é sempre este código

const passo1 = document.getElementById('passo1');
const passo2 = document.getElementById('passo2');
const campoCpf = document.getElementById('cpf');
const campoSenha = document.getElementById('senha');
const campoCodigo = document.getElementById('codigo');
const situacao = document.getElementById('status');

document.getElementById('mostrar').addEventListener('change', (evento) => {
  campoSenha.type = evento.target.checked ? 'text' : 'password';
});

passo1.addEventListener('submit', (evento) => {
  evento.preventDefault();
  const numeros = Claro.digitos(campoCpf.value).length;
  const erroCpf = numeros === 11 ? '' : (numeros ? `O CPF tem 11 números. Você digitou ${numeros}.` : 'Digite seu CPF.');
  const semErros = [
    Claro.mostrarErro('cpf-erro', erroCpf, campoCpf),
    Claro.mostrarErro('senha-erro', campoSenha.value ? '' : 'Digite sua senha.', campoSenha),
  ].every(Boolean);
  if (!semErros) {
    situacao.textContent = 'Há campos para corrigir. O que você digitou foi mantido.';
    return;
  }
  passo1.hidden = true;
  passo2.hidden = false;
  situacao.textContent = '';
  document.getElementById('t2').focus();
});

document.getElementById('link-email').addEventListener('click', () => {
  situacao.textContent = 'Enviamos um link de acesso para o seu e-mail cadastrado. Ele vale por 1 hora.';
});
document.getElementById('reenviar').addEventListener('click', () => {
  situacao.textContent = 'Enviamos um novo código. Ele vale por 10 minutos.';
});

passo2.addEventListener('submit', (evento) => {
  evento.preventDefault();
  const codigo = Claro.digitos(campoCodigo.value);
  if (!Claro.mostrarErro('codigo-erro', codigo.length === 6 ? '' : `O código tem 6 números. Você digitou ${codigo.length}.`, campoCodigo)) return;
  if (codigo !== CODIGO_DO_SMS) {
    Claro.mostrarErro('codigo-erro', 'Esse código não confere. Confira o SMS ou peça outro código.', campoCodigo);
    return;
  }
  location.href = 'index.html';
});
