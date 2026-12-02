---
title: Resultados da avaliação
description: Avaliação analítica do CLARO — um portal de clínica fictícia em duas versões, 7 páginas e 6 tarefas, medido com 33 testes automatizados, o checklist e a rubrica.
---

# Resultados da avaliação

**No portal original, o verificador automático de acessibilidade só encontrou problemas de contraste — enquanto o checklist do CLARO encontrou 29 itens não atendidos e os testes por tarefa mostraram perda de dados, códigos que expiram, cancelamento sem volta e resultados de exame indicados só por cor.** A versão ajustada atendeu 28 dos 30 itens; as 2 falhas que restaram foram encontradas pelo próprio checklist.

## Como a avaliação foi feita

O plano previa auditar 5 serviços reais com dois avaliadores e fazer um teste piloto com colegas. Sem tempo para envolver outras pessoas antes da entrega final, ele foi substituído por uma **avaliação analítica**, feita pelo autor, sobre um portal fictício construído para isso.

**O portal da Clínica Exemplo** tem 7 páginas e 6 tarefas, cada uma pensada para exercitar um grupo de dificuldades ([ver a demonstração](demo/index.html)):

| Tarefa | Página | Dificuldades mais exercitadas |
|---|---|---|
| Achar o que fazer | Início | Atenção, percepção, fadiga cognitiva |
| Entrar com senha e código por SMS | Entrar | Memória, velocidade de processamento |
| Marcar uma consulta | Marcar consulta | Memória, planejamento, velocidade, fadiga |
| Cancelar uma consulta | Minhas consultas | Planejamento, comunicação social |
| Entender o resultado de um exame | Resultados de exames | Leitura e linguagem, números, percepção |
| Pagar, à vista ou parcelado | Pagamentos | Números e cálculo, atenção |
| Tirar uma dúvida | Atendimento | Comunicação social, leitura |

- A [versão original](demo/original/index.html) reúne, de propósito, barreiras comuns em serviços reais.
- A [versão ajustada](demo/ajustada/index.html) faz as mesmas tarefas aplicando os princípios e o checklist do CLARO.

**Três instrumentos:**

1. **33 testes automatizados.** Um script com navegador automatizado (Playwright) faz cada tarefa como uma pessoa faria e registra o que acontece — inclusive esperando 70 segundos ou 3 minutos, com o relógio do navegador controlado. O script está no repositório (`avaliacao/medir.py`) e os números brutos em [avaliacao-demo-medidas.json](assets/avaliacao-demo-medidas.json).
2. **Checklist de 30 itens e rubrica**, aplicados ao portal inteiro, com justificativa item a item ([planilha da pontuação](assets/avaliacao-demo-checklist.csv)).
3. **Cobertura por dificuldade**: para cada perfil, quantos dos seus itens prioritários do checklist foram atendidos.

## Testes automatizados

A versão original passou em **0 dos 33** testes; a ajustada, em **33 dos 33**.

| Tarefa | Teste | Versão original | Versão ajustada |
|---|---|---|---|
| Geral | Nenhuma violação do axe-core (7 páginas) | ✗ 14 (só contraste) | ✓ 0 |
|  | Menu na mesma ordem em todas as páginas | ✗ 4 ordens | ✓ 1 ordem |
| Início | Nada muda na tela em 7 s sem ação | ✗ 3 mudanças | ✓ 0 mudanças |
|  | Nenhum pop-up abre sozinho | ✗ abriu | ✓ não abre |
|  | Nenhum link só com ícone | ✗ 7 links | ✓ 0 links |
|  | Nenhuma animação contínua | ✗ há | ✓ não há |
| Entrar | Sem CAPTCHA | ✗ exige | ✓ não exige |
|  | Colar na senha funciona | ✗ bloqueado | ✓ funciona |
|  | CPF sem pontos aceito | ✗ não | ✓ sim |
|  | Colar o código do SMS funciona | ✗ bloqueado | ✓ funciona |
|  | Código continua no campo após 70 s | ✗ apagado | ✓ sim |
| Marcar consulta | No máximo 8 campos por tela | ✗ 17 campos | ✓ 4 campos |
|  | Dados mantidos após 3 min parado | ✗ 0 de 3 | ✓ 3 de 3 |
|  | Dados mantidos após recarregar | ✗ 0 de 3 | ✓ 3 de 3 |
|  | Todo campo com erro tem explicação | ✗ 0 de 16 | ✓ 4 de 4 |
|  | Valor a pagar em reais | ✗ não | ✓ sim |
|  | Confirmação visível após 4 s | ✗ sumiu | ✓ sim |
| Minhas consultas | Pede confirmação antes de cancelar | ✗ apaga na hora | ✓ sim |
|  | Cancelamento pode ser desfeito | ✗ não | ✓ sim |
|  | Aviso visível após 4 s | ✗ sumiu | ✓ sim |
|  | Nenhuma sigla sem explicação | ✗ 7 siglas | ✓ 0 siglas |
| Resultado de exame | Tem resumo em linguagem simples | ✗ não | ✓ sim |
|  | Situação em texto, não só em cor | ✗ 0 de 8 | ✓ 8 de 8 |
|  | Nenhuma sigla sem explicação | ✗ 8 siglas | ✓ 0 siglas |
|  | Diz o que fazer | ✗ não | ✓ sim |
| Pagamento | Parcelado mostra o total | ✗ não | ✓ sim |
|  | Mostra a diferença em reais | ✗ não | ✓ sim |
|  | Prazo com dia da semana | ✗ só 15/12 | ✓ sim |
|  | Sem contagem regressiva | ✗ há | ✓ não há |
|  | Código do boleto visível após 4 s | ✗ sumiu | ✓ sim |
| Atendimento | Canal por escrito com uma pessoa | ✗ só telefone | ✓ sim |
|  | Robô passa para uma pessoa | ✗ nunca, em 5 tentativas | ✓ após 2 mensagens |
|  | Respostas sem emoji no lugar de palavras | ✗ com emoji | ✓ sem emoji |

**Legibilidade (Flesch adaptado ao português, aproximado):** texto de abertura do agendamento −16,7 na original e 84,1 na ajustada; primeiro texto do resultado de exame −19,1 na original e 72,7 na ajustada.

!!! warning "Como ler o placar de 33 a 0"
    Os testes foram escritos pelo mesmo autor que construiu as duas versões, a partir do checklist. O placar mostra que a versão ajustada cumpre o que o CLARO pede — **não** prova que ela funciona melhor para pessoas. O resultado mais independente da tabela é o primeiro: uma ferramenta que o autor não controla (o axe-core) só viu problemas de contraste.

## Checklist e rubrica

| Princípio | Original: itens | Original: nota | Ajustada: itens | Ajustada: nota |
|---|---|---|---|---|
| **C** Clareza | 0 de 6 | 0 · Bloqueante | 5 de 6 | 3 · Bom |
| **L** Leveza | 0 de 6 | 0 · Bloqueante | 6 de 6 | 4 · Exemplar |
| **A** Apoio à memória | 0 de 6 | 0 · Bloqueante | 6 de 6 | 4 · Exemplar |
| **R** Ritmo | 1 de 6 | **0 · Bloqueante** | 6 de 6 | 4 · Exemplar |
| **O** Orientação | 0 de 6 | 0 · Bloqueante | 5 de 6 | 3 · Bom |
| **Total** | **1 de 30** | | **28 de 30** | |

- **Ritmo zerado pela regra do bloqueio na original:** o código do SMS é apagado após 60 segundos e o agendamento é apagado após 3 minutos. Quem precisa de mais tempo não conclui as tarefas. O único item "atendido" (R5) é um "não se aplica": não há áudio nem vídeo.

## Por dificuldade

| Dificuldade | Itens prioritários atendidos: original | Ajustada |
|---|---|---|
| Atenção | 1 de 6 | 6 de 6 |
| Memória | 0 de 6 | 6 de 6 |
| Leitura e linguagem | 0 de 5 | 4 de 5 |
| Números e cálculo | 0 de 4 | 4 de 4 |
| Planejamento e organização | 0 de 6 | 5 de 6 |
| Velocidade de processamento | 1 de 5 | 5 de 5 |
| Percepção | 1 de 5 | 4 de 5 |
| Comunicação social | 0 de 5 | 5 de 5 |
| Fadiga cognitiva | 0 de 6 | 6 de 6 |

## Falhas encontradas na versão ajustada

O checklist também apontou problemas na versão que foi construída para atendê-lo — sinal de que ele funciona como instrumento, e não só como lista de boas intenções:

- **C6 — nível de leitura não conferido com o público.** Os textos têm frases curtas e boa pontuação no índice de Flesch, mas o item exige conferir a compreensão com pessoas. A revisão de literatura mostra que o índice sozinho não prevê compreensão ([Fajardo et al., 2014](literatura.md#leitura-e-linguagem)).
- **O1 — login sem indicação de etapa.** O login tem 2 passos (senha e código do SMS), mas não diz "passo 1 de 2". Quem se perde no meio não sabe quanto falta.

## O que os resultados mostram

1. **As ferramentas automáticas não veem barreiras cognitivas.** Nas 7 páginas da original, o axe-core encontrou 14 problemas — todos de contraste. CAPTCHA, código que expira, sessão que apaga o formulário, cancelamento sem volta, resultado de exame só por cor e robô sem saída passaram despercebidos.
2. **O checklist separa um serviço com barreiras de um serviço ajustado** — e também encontra falhas no serviço ajustado.
3. **Boa parte do checklist pode virar teste automatizado.** Perda de dados, limites de tempo, mudanças sem ação, confirmação antes de ações destrutivas, siglas sem explicação e status só por cor foram medidos por script — um caminho para levar o CLARO à integração contínua.
4. **Mudanças simples resolvem barreiras graves.** Nenhuma correção exigiu tecnologia nova: guardar o rascunho, tirar limites de tempo, explicar siglas, mostrar o total em reais, pedir confirmação e oferecer uma pessoa por escrito.

## Limitações

!!! warning "Leia os resultados com estas ressalvas"
    - **Um único avaliador, que também construiu as duas versões e escreveu os testes.** As medidas automatizadas tornam a avaliação repetível, mas não eliminam o viés.
    - **Nenhuma pessoa usou o portal.** A avaliação mostra que a versão ajustada cumpre o checklist, não que ela reduz tempo, erros ou abandono. A [hipótese do projeto](avaliacao.md#hipotese-a-testar) continua por testar.
    - **Portal fictício.** A versão original foi montada para reunir barreiras comuns, não copiada de um serviço real.
    - **Legibilidade aproximada.** As sílabas foram contadas por grupos de vogais; o índice serve para comparar as versões, não como valor absoluto.

Os próximos passos estão na [conclusão](conclusao.md#trabalho-futuro).
