// Clínica Exemplo — VERSÃO COM O CLARO — atendimento.
// Assuntos em botões e respostas literais, sem emoji no lugar de palavras (perfil Comunicação social);
// depois de 2 mensagens sem entender, a conversa passa para uma pessoa da equipe, por escrito.
'use strict';

const RESPOSTAS = {
  remarcar: 'Para remarcar, abra Minhas consultas, cancele a consulta atual e marque outra. Cancelar com 1 dia de antecedência não tem custo.',
  resultado: 'Abra Resultados de exames. No topo há um resumo em linguagem simples. Se a dúvida continuar, posso chamar uma pessoa da equipe.',
  boleto: 'Abra Pagamentos. Lá aparece quanto você deve, até quando, e o botão para gerar o boleto.',
};
const PALAVRAS_CHAVE = {
  remarcar: /remarc|mudar.*(dia|hor|data)|trocar.*(dia|hor|data)/i,
  resultado: /resultad|exame|laudo/i,
  boleto: /boleto|pagar|pagamento|parcel/i,
};
const LIMITE_SEM_ENTENDER = 2;
const PREFIXO = { pessoa: 'Você: ', robo: 'Assistente: ', humano: 'Equipe: ' };

const conversa = document.getElementById('conversa');
const campoTexto = document.getElementById('texto');
let mensagensSemEntender = 0;
let comPessoa = false;

function escrever(quem, texto) {
  const balao = document.createElement('p');
  balao.className = `balao ${quem}`;
  balao.textContent = PREFIXO[quem] + texto;
  conversa.append(balao);
}

function chamarPessoa() {
  if (comPessoa) return;
  comPessoa = true;
  escrever('robo', 'Vou passar sua conversa para uma pessoa da equipe. Ela responde por aqui, por escrito, em até 1 hora. '
    + 'Você pode fechar a página: avisamos por SMS quando houver resposta.');
}

function responder(texto) {
  if (comPessoa) {
    escrever('humano', 'Recebemos sua mensagem e respondemos em até 1 hora.');
    return;
  }
  const assunto = Object.keys(PALAVRAS_CHAVE).find((chave) => PALAVRAS_CHAVE[chave].test(texto));
  if (assunto) {
    mensagensSemEntender = 0;
    escrever('robo', RESPOSTAS[assunto]);
    return;
  }
  mensagensSemEntender += 1;
  if (mensagensSemEntender >= LIMITE_SEM_ENTENDER) chamarPessoa();
  else escrever('robo', 'Não entendi. Escolha um dos assuntos acima ou escreva de outro jeito.');
}

document.querySelectorAll('[data-assunto]').forEach((botao) => {
  botao.addEventListener('click', () => {
    escrever('pessoa', botao.textContent.trim());
    escrever('robo', RESPOSTAS[botao.dataset.assunto]);
  });
});
document.getElementById('pessoa').addEventListener('click', chamarPessoa);
document.getElementById('form').addEventListener('submit', (evento) => {
  evento.preventDefault();
  const texto = campoTexto.value.trim();
  if (!texto) return;
  escrever('pessoa', texto);
  campoTexto.value = '';
  responder(texto);
});
