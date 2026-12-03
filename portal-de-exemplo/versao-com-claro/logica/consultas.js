// Clínica Exemplo — VERSÃO COM O CLARO — minhas consultas.
// Nomes por extenso, sem siglas (C3); cancelar pede confirmação e diz as consequências (O4);
// a mensagem fica na tela e o cancelamento pode ser desfeito (O6, R1).
'use strict';

const CONSULTAS = [
  { id: 1, data: '2026-12-04', hora: '08:00', especialidade: 'Clínica geral', profissional: 'Dra. Marta Lima', unidade: 'Centro — Rua A, 100' },
  { id: 2, data: '2026-12-11', hora: '14:00', especialidade: 'Cardiologia', profissional: 'Dr. Paulo Rocha', unidade: 'Aldeota — Avenida B, 250' },
  { id: 3, data: '2026-12-18', hora: '09:30', especialidade: 'Dermatologia', profissional: 'Dra. Ana Costa', unidade: 'Messejana — Rua C, 30' },
];

const lista = document.getElementById('lista');
const situacao = document.getElementById('status');
const quantidade = document.getElementById('qtd');
const canceladas = new Set();
const diaDaSemana = new Intl.DateTimeFormat('pt-BR', { weekday: 'short' });
const nomeDoMes = new Intl.DateTimeFormat('pt-BR', { month: 'short' });

function blocoDaData(dataIso) {
  const [ano, mes, dia] = dataIso.split('-').map(Number);
  const data = new Date(ano, mes - 1, dia);
  return `<div class="data-bloco" aria-hidden="true"><span>${diaDaSemana.format(data).replace('.', '')}</span>`
    + `<b>${dia}</b><span>${nomeDoMes.format(data).replace('.', '')}</span></div>`;
}

function desenharLista() {
  lista.innerHTML = '';
  CONSULTAS.filter((c) => !canceladas.has(c.id)).forEach((c) => {
    const cartao = document.createElement('section');
    cartao.className = 'cartao consulta';
    cartao.dataset.consulta = c.id;
    cartao.setAttribute('aria-labelledby', `c${c.id}`);
    cartao.innerHTML = `${blocoDaData(c.data)}<div><h2 id="c${c.id}">${c.especialidade}</h2>
<p>${Claro.prazo(c.data)}, às ${c.hora}<br>${c.profissional}<br>Unidade ${c.unidade}</p>
<div class="acoes"><button type="button" class="btn btn-contorno" data-cancelar="${c.id}">Cancelar esta consulta</button></div></div>`;
    lista.append(cartao);
  });
  const restantes = CONSULTAS.length - canceladas.size;
  quantidade.textContent = restantes === 1 ? '1 consulta marcada' : `${restantes} consultas marcadas`;
  lista.querySelectorAll('[data-cancelar]').forEach((botao) => {
    botao.addEventListener('click', () => pedirConfirmacao(Number(botao.dataset.cancelar), botao));
  });
}

function pedirConfirmacao(id, botao) {
  const c = CONSULTAS.find((x) => x.id === id);
  const caixa = document.createElement('div');
  caixa.className = 'confirmar';
  caixa.innerHTML = `<p><b>Cancelar a consulta de ${c.especialidade}, ${Claro.prazo(c.data)}, às ${c.hora}?</b></p>
<p>Não há custo. O horário fica livre para outra pessoa. Você pode marcar de novo quando quiser.</p>
<div class="acoes" style="margin-top:14px"><button type="button" class="btn btn-primario" data-sim>Sim, cancelar</button>
<button type="button" class="btn btn-contorno" data-nao>Não, manter a consulta</button></div>`;
  botao.closest('.acoes').replaceWith(caixa);
  caixa.querySelector('[data-sim]').addEventListener('click', () => cancelar(c));
  caixa.querySelector('[data-nao]').addEventListener('click', desenharLista);
  caixa.querySelector('[data-sim]').focus();
}

function cancelar(c) {
  canceladas.add(c.id);
  desenharLista();
  const desfazer = document.createElement('button');
  desfazer.type = 'button';
  desfazer.className = 'btn btn-contorno';
  desfazer.style.marginLeft = '8px';
  desfazer.textContent = 'Desfazer o cancelamento';
  desfazer.addEventListener('click', () => {
    canceladas.delete(c.id);
    desenharLista();
    situacao.textContent = `A consulta de ${c.especialidade} voltou para a sua lista.`;
  });
  situacao.replaceChildren(`Consulta de ${c.especialidade} cancelada. `, desfazer);
  document.getElementById('t-lista').focus();
}

desenharLista();
