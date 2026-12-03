---
title: Resultados da avaliação
description: Avaliação analítica do CLARO — o portal de uma clínica fictícia em duas versões, 7 páginas e 7 tarefas, medido com três ferramentas automáticas, 34 testes por tarefa, o checklist e a rubrica.
---

# Resultados da avaliação

**As ferramentas automáticas deram nota média 94 (de 100) à versão com barreiras do portal e só encontraram problemas técnicos: contraste, nome acessível e alvo pequeno. Nenhuma viu as barreiras cognitivas.** Os 34 testes por tarefa do CLARO falharam todos na versão com barreiras, e o checklist encontrou 29 itens não atendidos. A versão com o CLARO passou nos 34 testes, teve nota 100 em todas as páginas e atendeu 29 dos 30 itens. O item que falta (C6) exige conferir a leitura com pessoas.

## Como a avaliação foi feita

O plano previa auditar 5 serviços reais com dois avaliadores e fazer um teste piloto com colegas. Sem tempo para envolver outras pessoas antes da entrega final, ele foi substituído por uma **avaliação analítica**, feita pelo autor, sobre um portal fictício construído para isso.

**O portal da Clínica Exemplo** tem 7 páginas e 7 tarefas, cada uma pensada para exercitar um grupo de dificuldades ([ver o portal de exemplo](portal-de-exemplo/index.html)):

| Tarefa | Página | Dificuldades mais exercitadas |
|---|---|---|
| Achar o que fazer | Início | Atenção, percepção, fadiga cognitiva |
| Entrar com senha e código por SMS | Entrar | Memória, velocidade de processamento |
| Marcar uma consulta | Marcar consulta | Memória, planejamento, velocidade, fadiga |
| Cancelar uma consulta | Minhas consultas | Planejamento, comunicação social |
| Entender o resultado de um exame | Resultado de exame | Leitura e linguagem, números, percepção |
| Pagar, à vista ou parcelado | Pagamento | Números e cálculo, atenção |
| Tirar uma dúvida | Atendimento | Comunicação social, leitura |

- A [versão com barreiras](portal-de-exemplo/versao-com-barreiras/index.html) parece um portal moderno e bem-acabado. Ela foi feita como faria uma equipe que cuida do básico técnico — campos e ícones com nome acessível, textos alternativos — mas não da cognição. Por isso reúne, de propósito, barreiras comuns em serviços reais.
- A [versão com o CLARO](portal-de-exemplo/versao-com-claro/index.html) faz as mesmas tarefas aplicando os princípios e o checklist do CLARO.
- **As duas versões têm a mesma marca, as mesmas fontes, cores e componentes.** Assim, a diferença entre elas não é de estética, e sim das decisões que afetam a atenção, a memória, a leitura e o planejamento.

**Quatro instrumentos:**

1. **Dados de acessibilidade por página**, de três ferramentas automáticas que o autor não controla: **axe-core 4** (Deque), **HTML_CodeSniffer 2.5** (Squiz, padrão WCAG2AA) e a nota de acessibilidade do **Lighthouse 12** (Google), todas com os critérios A e AA da WCAG.
2. **34 testes por tarefa.** Um script com navegador automatizado (Playwright) faz cada tarefa como uma pessoa faria e registra o que acontece — inclusive esperando 70 segundos ou 3 minutos, com o relógio do navegador controlado.
3. **Checklist de 30 itens e rubrica**, aplicados ao portal inteiro, com justificativa item a item ([planilha da pontuação](https://github.com/Emmanuel-Sampaio/claro-acessibilidade-cognitiva/blob/main/avaliacao/resultados/checklist-pontuacao.csv)).
4. **Cobertura por dificuldade**: para cada perfil, quantos dos seus itens prioritários do checklist foram atendidos.

Tudo o que é preciso para refazer a avaliação está na pasta [`avaliacao/`](https://github.com/Emmanuel-Sampaio/claro-acessibilidade-cognitiva/tree/main/avaliacao) do repositório: os scripts, as instruções e os resultados — [medidas brutas (JSON)](https://github.com/Emmanuel-Sampaio/claro-acessibilidade-cognitiva/blob/main/avaliacao/resultados/medidas.json) e [dados por página (CSV)](https://github.com/Emmanuel-Sampaio/claro-acessibilidade-cognitiva/blob/main/avaliacao/resultados/dados-por-pagina.csv). O código das duas versões do portal está na pasta [`portal-de-exemplo/`](https://github.com/Emmanuel-Sampaio/claro-acessibilidade-cognitiva/tree/main/portal-de-exemplo).

## Dados de acessibilidade por página

Cada célula mostra **versão com barreiras → versão com o CLARO**.

| Página | Lighthouse (0 a 100) | axe-core: problemas | HTML_CodeSniffer: erros | Testes do CLARO reprovados |
|---|---|---|---|---|
| Início | 91 → 100 | 13 → 0 | 9 → 0 | 4 de 4 → 0 de 4 |
| Entrar | 94 → 100 | 5 → 0 | 3 → 0 | 6 de 6 → 0 de 6 |
| Marcar consulta | 96 → 100 | 12 → 0 | 11 → 0 | 6 de 6 → 0 de 6 |
| Minhas consultas | 94 → 100 | 12 → 0 | 11 → 0 | 4 de 4 → 0 de 4 |
| Resultado de exame | 94 → 100 | 14 → 0 | 13 → 0 | 4 de 4 → 0 de 4 |
| Pagamento | 96 → 100 | 8 → 0 | 7 → 0 | 5 de 5 → 0 de 5 |
| Atendimento | 94 → 100 | 7 → 0 | 6 → 0 | 3 de 3 → 0 de 3 |
| **Portal** | **média 94,1 → 100** | **71 → 0** | **60 → 0** | **34 de 34 → 0 de 34** |

Os 2 testes que valem para o portal inteiro (axe-core e ordem do menu) estão no total, não nas páginas.

- **O que as ferramentas encontraram na versão com barreiras** são problemas reais, mas técnicos: 55 textos com **contraste** insuficiente, 14 controles cujo **nome acessível** é diferente do texto visível (o sino de notificações e o avatar) e 2 **alvos pequenos** demais (pontos do carrossel). O HTML_CodeSniffer só apontou contraste.
- **Medidas simples também separam as versões:** a menor fonte da versão com barreiras tem 10,5 px; a da versão com o CLARO, 15 px. A versão com barreiras tem de 10 a 15 controles só com ícone por página; a versão com o CLARO, nenhum. Na versão com barreiras, 3 páginas mudam sozinhas em 7 segundos sem nenhuma ação; na versão com o CLARO, nenhuma.

!!! info "As ferramentas e o CLARO se completam"
    Os problemas de contraste, nome acessível e alvo pequeno não fazem parte do checklist do CLARO — eles já são cobertos pela WCAG técnica e pelas ferramentas. O CLARO cobre o que as ferramentas não veem. Um serviço precisa passar nos dois.

## Testes por tarefa

A versão com barreiras passou em **0 dos 34** testes; a versão com o CLARO, em **34 dos 34**.

| Tarefa | Teste | Versão com barreiras | Versão com o CLARO |
|---|---|---|---|
| Geral | Nenhuma violação do axe-core (7 páginas) | ✗ 71 (contraste, nome acessível, alvo pequeno) | ✓ 0 |
|  | Menu na mesma ordem em todas as páginas | ✗ 4 ordens | ✓ 1 ordem |
| Início | Nada muda na tela em 7 s sem ação | ✗ 7 mudanças | ✓ 0 mudanças |
|  | Nenhum pop-up abre sozinho | ✗ abriu | ✓ não abre |
|  | Nenhum link só com ícone | ✗ 10 links | ✓ 0 links |
|  | Nenhuma animação contínua | ✗ há | ✓ não há |
| Entrar | Sem CAPTCHA | ✗ exige | ✓ não exige |
|  | Colar na senha funciona | ✗ bloqueado | ✓ funciona |
|  | CPF sem pontos aceito | ✗ não | ✓ sim |
|  | Diz em que passo a pessoa está | ✗ não | ✓ passo 1 de 2 |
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

**Legibilidade (Flesch adaptado ao português, aproximado):** texto de abertura do agendamento −16,7 na versão com barreiras e 87,0 na versão com o CLARO; primeiro texto do resultado de exame −19,1 na versão com barreiras e 74,4 na versão com o CLARO.

!!! warning "Como ler o placar de 34 a 0"
    Os testes foram escritos pelo mesmo autor que construiu as duas versões, a partir do checklist. O placar mostra que a versão com o CLARO cumpre o que o CLARO pede — **não** prova que ela funciona melhor para pessoas. Os resultados mais independentes são os das três ferramentas automáticas, que o autor não controla: elas deram nota alta à versão com barreiras e não viram nenhuma das barreiras da tabela acima.

## Checklist e rubrica

| Princípio | Com barreiras: itens | Com barreiras: nota | Com o CLARO: itens | Com o CLARO: nota |
|---|---|---|---|---|
| **C** Clareza | 0 de 6 | 0 · Bloqueante | 5 de 6 | 3 · Bom |
| **L** Leveza | 0 de 6 | 0 · Bloqueante | 6 de 6 | 4 · Exemplar |
| **A** Apoio à memória | 0 de 6 | 0 · Bloqueante | 6 de 6 | 4 · Exemplar |
| **R** Ritmo | 1 de 6 | **0 · Bloqueante** | 6 de 6 | 4 · Exemplar |
| **O** Orientação | 0 de 6 | 0 · Bloqueante | 6 de 6 | 4 · Exemplar |
| **Total** | **1 de 30** | | **29 de 30** | |

- **Ritmo zerado pela regra do bloqueio na versão com barreiras:** o código do SMS é apagado após 60 segundos e o agendamento é apagado após 3 minutos. Quem precisa de mais tempo não conclui as tarefas. O único item "atendido" (R5) é um "não se aplica": não há áudio nem vídeo.

## Por dificuldade

| Dificuldade | Itens prioritários atendidos: com barreiras | Com o CLARO |
|---|---|---|
| Atenção | 1 de 6 | 6 de 6 |
| Memória | 0 de 6 | 6 de 6 |
| Leitura e linguagem | 0 de 5 | 4 de 5 |
| Números e cálculo | 0 de 4 | 4 de 4 |
| Planejamento e organização | 0 de 6 | 6 de 6 |
| Velocidade de processamento | 1 de 5 | 5 de 5 |
| Percepção | 1 de 5 | 4 de 5 |
| Comunicação social | 0 de 5 | 5 de 5 |
| Fadiga cognitiva | 0 de 6 | 6 de 6 |

## Falhas encontradas na versão com o CLARO

O checklist também aponta problemas na versão que foi construída para atendê-lo — sinal de que ele funciona como instrumento, e não só como lista de boas intenções:

- **C6 — nível de leitura não conferido com o público.** Os textos têm frases curtas e boa pontuação no índice de Flesch, mas o item exige conferir a compreensão com pessoas. A revisão de literatura mostra que o índice sozinho não prevê compreensão ([Fajardo et al., 2014](literatura.md#leitura-e-linguagem)). Esta falha só se resolve com o teste com pessoas.
- **O1 — login sem indicação de etapa (corrigida).** Na primeira rodada da avaliação, o checklist apontou que o login tinha 2 passos sem dizer "passo 1 de 2". A falha foi corrigida nesta versão e virou um dos 34 testes.

## O que os resultados mostram

1. **As ferramentas automáticas não veem barreiras cognitivas.** Lighthouse, axe-core e HTML_CodeSniffer deram nota média 94 à versão com barreiras e apontaram só contraste, nome acessível e alvo pequeno. CAPTCHA, código que expira, sessão que apaga o formulário, cancelamento sem volta, resultado de exame só por cor e robô sem saída passaram despercebidos pelas três.
2. **O checklist separa um serviço com barreiras de um serviço ajustado** — e também encontra falhas no serviço ajustado.
3. **Boa parte do checklist pode virar teste automatizado.** Perda de dados, limites de tempo, mudanças sem ação, confirmação antes de ações destrutivas, siglas sem explicação e status só por cor foram medidos por script — um caminho para levar o CLARO à integração contínua.
4. **Mudanças simples resolvem barreiras graves.** Nenhuma correção exigiu tecnologia nova nem mudança de visual: guardar o rascunho, tirar limites de tempo, explicar siglas, mostrar o total em reais, pedir confirmação e oferecer uma pessoa por escrito.

## Limitações

!!! warning "Leia os resultados com estas ressalvas"
    - **Um único avaliador, que também construiu as duas versões e escreveu os testes.** As medidas automatizadas tornam a avaliação repetível, mas não eliminam o viés.
    - **Nenhuma pessoa usou o portal.** A avaliação mostra que a versão com o CLARO cumpre o checklist, não que ela reduz tempo, erros ou abandono. A [hipótese do projeto](avaliacao.md#hipotese-a-testar) continua por testar.
    - **Portal fictício.** A versão com barreiras foi montada para reunir barreiras comuns, não copiada de um serviço real.
    - **Legibilidade aproximada.** As sílabas foram contadas por grupos de vogais; o índice serve para comparar as versões, não como valor absoluto.

Os próximos passos estão na [conclusão](conclusao.md#trabalho-futuro).
