// Clínica Exemplo — VERSÃO COM BARREIRAS — minhas consultas.
// Barreiras de propósito: a lixeira apaga na hora, sem confirmar nem desfazer (O4),
// e o aviso some em 2 segundos (O6).
'use strict';

const TEMPO_DO_AVISO_MS = 2000;
const aviso = document.getElementById('toast');

document.querySelectorAll('.lixeira').forEach((botao) => {
  botao.addEventListener('click', () => {
    botao.closest('tr').remove();
    aviso.hidden = false;
    setTimeout(() => { aviso.hidden = true; }, TEMPO_DO_AVISO_MS);
  });
});
