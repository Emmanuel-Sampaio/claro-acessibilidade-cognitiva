// Clínica Exemplo — VERSÃO COM O CLARO — marcar consulta.
// 4 etapas com no máximo 4 campos (L2), quanto falta (L5), rascunho guardado (A6),
// erros que explicam (O2), valor em reais (A3), revisão antes de confirmar (O4)
// e confirmação que fica na tela (O6).
'use strict';

const CHAVE_DO_RASCUNHO = 'claro-demo-agendamento';
const TITULOS = { 1: 'Seus dados', 2: 'Consulta', 3: 'Pagamento', 4: 'Revisão' };
const MINUTOS_POR_ETAPA = { 1: 1.5, 2: 1, 3: 0.5, 4: 1 };
const VALOR_NO_DIA = { basico: 'R$ 45,00', plus: 'R$ 0,00', particular: 'R$ 150,00' };
const NOME_DO_PAGAMENTO = { basico: 'Plano Básico', plus: 'Plano Plus', particular: 'Sem plano' };
const HORARIOS = ['08:00', '14:00'];

const $ = (seletor) => document.querySelector(seletor);
const formulario = $('#form');
const situacao = $('#status');
let etapa = 1;

// ---- Dias disponíveis: por extenso, com dia da semana e "em N dias" (perfil Números) ----
function montarDias() {
  const relativo = new Intl.RelativeTimeFormat('pt-BR', { numeric: 'auto' });
  const extenso = new Intl.DateTimeFormat('pt-BR', { weekday: 'long', day: 'numeric', month: 'long' });
  const hoje = new Date();
  hoje.setHours(0, 0, 0, 0);
  let diasUteis = 0;
  for (let adiante = 2; diasUteis < 3; adiante++) {
    const dia = new Date(hoje);
    dia.setDate(hoje.getDate() + adiante);
    if (dia.getDay() === 0 || dia.getDay() === 6) continue; // sem fim de semana
    HORARIOS.forEach((hora) => {
      const valor = `${extenso.format(dia)}, às ${hora}`;
      const opcao = document.createElement('label');
      opcao.className = 'opcao';
      opcao.innerHTML = `<input type="radio" name="dia" value="${valor}"> <span>${valor}<small>${relativo.format(adiante, 'day')}</small></span>`;
      $('#dias').append(opcao);
    });
    diasUteis++;
  }
}

// ---- Rascunho guardado neste aparelho ----
function guardarRascunho() {
  const dados = { etapa };
  for (const campo of formulario.elements) {
    if (!campo.name) continue;
    if (campo.type === 'radio') { if (campo.checked) dados[campo.name] = campo.value; }
    else dados[campo.name] = campo.value;
  }
  Claro.rascunho.guardar(CHAVE_DO_RASCUNHO, dados);
}

function recuperarRascunho() {
  const dados = Claro.rascunho.ler(CHAVE_DO_RASCUNHO);
  if (!dados) return false;
  for (const campo of formulario.elements) {
    if (!campo.name || !(campo.name in dados)) continue;
    if (campo.type === 'radio') campo.checked = campo.value === dados[campo.name];
    else campo.value = dados[campo.name];
  }
  etapa = dados.etapa || 1;
  return true;
}

// ---- Etapas ----
function mostrarEtapa(n) {
  etapa = n;
  formulario.querySelectorAll('fieldset').forEach((grupo) => { grupo.hidden = Number(grupo.dataset.etapa) !== n; });
  formulario.querySelectorAll('.etapas li').forEach((item) => {
    const numero = Number(item.dataset.etapa);
    if (numero === n) item.setAttribute('aria-current', 'step');
    else item.removeAttribute('aria-current');
    item.classList.toggle('feita', numero < n);
  });
  $('#t-etapa').textContent = `${TITULOS[n]} (etapa ${n} de 4)`;
  const minutosRestantes = Object.keys(MINUTOS_POR_ETAPA).filter((k) => k > n).reduce((soma, k) => soma + MINUTOS_POR_ETAPA[k], 0);
  $('#falta').textContent = n === 4 ? 'Esta é a última etapa.' : `Depois desta, faltam ${4 - n} etapas: cerca de ${Math.ceil(minutosRestantes)} minutos.`;
  $('#voltar').hidden = n === 1;
  $('#avancar').textContent = n === 4 ? 'Confirmar consulta' : 'Continuar';
  if (n === 4) montarRevisao();
  guardarRascunho();
  $('#t-etapa').focus();
}

// ---- Validação: o que aconteceu e como corrigir, ligado ao campo ----
function validarEtapa(n) {
  const resultados = [];
  if (n === 1) {
    const cpf = Claro.digitos($('#cpf').value);
    const celular = Claro.digitos($('#cel').value);
    resultados.push(Claro.mostrarErro('nome-erro', $('#nome').value.trim() ? '' : 'Digite seu nome completo.', $('#nome')));
    resultados.push(Claro.mostrarErro('cpf-erro', cpf.length === 11 ? '' : (cpf.length ? `O CPF tem 11 números. Você digitou ${cpf.length}.` : 'Digite seu CPF.'), $('#cpf')));
    resultados.push(Claro.mostrarErro('nasc-erro', $('#nasc').value ? '' : 'Escolha sua data de nascimento.', $('#nasc')));
    resultados.push(Claro.mostrarErro('cel-erro', [10, 11].includes(celular.length) ? '' : 'O celular tem 11 números com o DDD. Exemplo: 85 91234-5678.', $('#cel')));
  }
  if (n === 2) {
    resultados.push(Claro.mostrarErro('esp-erro', formulario.esp.value ? '' : 'Escolha uma especialidade.'));
    resultados.push(Claro.mostrarErro('dia-erro', formulario.dia.value ? '' : 'Escolha um dia e horário.'));
  }
  if (n === 3) resultados.push(Claro.mostrarErro('pag-erro', formulario.pag.value ? '' : 'Escolha como você vai pagar.'));

  const semErros = resultados.every(Boolean);
  if (semErros) {
    situacao.textContent = '';
  } else {
    situacao.textContent = 'Há campos para corrigir nesta etapa. O que você já digitou foi mantido.';
    const grupo = `fieldset[data-etapa="${n}"]`;
    const primeiro = formulario.querySelector(`${grupo} [aria-invalid="true"]`) || formulario.querySelector(`${grupo} input`);
    if (primeiro) primeiro.focus();
  }
  return semErros;
}

// ---- Revisão antes de confirmar, com botão para alterar cada parte ----
function montarRevisao() {
  const itens = [
    ['Nome', formulario.nome.value, 1], ['Celular', formulario.cel.value, 1],
    ['Especialidade', formulario.esp.value, 2], ['Dia e horário', formulario.dia.value, 2],
    ['Pagamento', NOME_DO_PAGAMENTO[formulario.pag.value], 3],
  ];
  const lista = $('#resumo');
  lista.innerHTML = '';
  itens.forEach(([titulo, valor, etapaDoItem]) => {
    const termo = document.createElement('dt');
    termo.textContent = titulo;
    const descricao = document.createElement('dd');
    const texto = document.createElement('span');
    texto.textContent = valor;
    const alterar = document.createElement('button');
    alterar.type = 'button';
    alterar.className = 'btn btn-contorno';
    alterar.textContent = `Alterar ${titulo.toLowerCase()}`;
    alterar.addEventListener('click', () => mostrarEtapa(etapaDoItem));
    descricao.append(texto, alterar);
    lista.append(termo, descricao);
  });
  $('#total').textContent = `Você vai pagar ${VALOR_NO_DIA[formulario.pag.value]} no dia da consulta.`;
}

function concluir() {
  formulario.hidden = true;
  $('#fim').hidden = false;
  $('#fim-texto').textContent = `${formulario.esp.value}, ${formulario.dia.value}, na unidade Centro (Rua A, 100). `
    + `Você vai pagar ${VALOR_NO_DIA[formulario.pag.value]} no dia. Enviamos a confirmação por SMS.`;
  Claro.rascunho.apagar(CHAVE_DO_RASCUNHO);
  $('#t-fim').focus();
}

// ---- Ligações ----
montarDias();
formulario.addEventListener('input', guardarRascunho);
formulario.addEventListener('change', guardarRascunho);
$('#comecar').addEventListener('click', () => {
  $('#inicio').hidden = true;
  formulario.hidden = false;
  mostrarEtapa(etapa);
});
$('#voltar').addEventListener('click', () => mostrarEtapa(Math.max(1, etapa - 1)));
formulario.addEventListener('submit', (evento) => {
  evento.preventDefault();
  if (!validarEtapa(etapa)) return;
  if (etapa < 4) mostrarEtapa(etapa + 1);
  else concluir();
});
$('#copiar').addEventListener('click', async () => {
  try {
    await navigator.clipboard.writeText($('#protocolo').textContent);
    situacao.textContent = 'Número copiado.';
  } catch (e) {
    situacao.textContent = 'Não foi possível copiar. O número é 48213.';
  }
});
if (recuperarRascunho()) $('#retomar').hidden = false;
