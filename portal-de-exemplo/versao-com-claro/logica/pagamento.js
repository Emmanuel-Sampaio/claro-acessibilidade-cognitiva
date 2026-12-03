// Clínica Exemplo — VERSÃO COM O CLARO — pagamento.
// O sistema faz a conta (A3): total do parcelado e diferença, calculados em centavos;
// prazo com dia da semana (perfil Números); o código do boleto fica na tela (O6).
'use strict';

const A_VISTA_CENTAVOS = 15000;
const PARCELA_CENTAVOS = 1490;
const PARCELAS = 12;
const VENCIMENTO = '2026-12-15';

const total = PARCELA_CENTAVOS * PARCELAS;
const diferenca = total - A_VISTA_CENTAVOS;
const formulario = document.getElementById('form');
const botaoGerar = document.getElementById('gerar');
const situacao = document.getElementById('status');

document.getElementById('texto-parcelas').textContent =
  `Total: ${Claro.reais(total)}. São ${Claro.reais(diferenca)} a mais do que à vista.`;
document.getElementById('prazo').textContent = Claro.prazo(VENCIMENTO);

// O botão diz exatamente o que vai acontecer
formulario.addEventListener('change', () => {
  botaoGerar.textContent = formulario.forma.value === '12x'
    ? `Gerar 12 boletos de ${Claro.reais(PARCELA_CENTAVOS)}`
    : `Gerar boleto de ${Claro.reais(A_VISTA_CENTAVOS)}`;
});

formulario.addEventListener('submit', (evento) => {
  evento.preventDefault();
  if (!Claro.mostrarErro('forma-erro', formulario.forma.value ? '' : 'Escolha à vista ou parcelado.')) return;
  const aVista = formulario.forma.value === 'vista';
  document.getElementById('boleto-texto').textContent = aVista
    ? `Valor: ${Claro.reais(A_VISTA_CENTAVOS)}. Pague até ${Claro.prazo(VENCIMENTO)}.`
    : `Primeira parcela: ${Claro.reais(PARCELA_CENTAVOS)}, até ${Claro.prazo(VENCIMENTO)}. As outras 11 vencem no dia 15 de cada mês. Total: ${Claro.reais(total)}.`;
  document.getElementById('boleto').hidden = false;
  document.getElementById('t-boleto').focus();
});

document.getElementById('copiar').addEventListener('click', async () => {
  try {
    await navigator.clipboard.writeText(document.getElementById('codigo').textContent);
    situacao.textContent = 'Código copiado.';
  } catch (e) {
    situacao.textContent = 'Não foi possível copiar. Selecione o código e copie manualmente.';
  }
});
