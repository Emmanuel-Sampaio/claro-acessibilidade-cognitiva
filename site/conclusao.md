---
title: Conclusão
description: O que o projeto CLARO entregou, o que a avaliação mostrou, suas limitações e os próximos passos.
---

# Conclusão

**O CLARO cumpriu seu objetivo principal: traduzir a WCAG 2.2 e o W3C COGA num guia em português, organizado por dificuldade, que um time de produto consegue aplicar.** A avaliação analítica — um portal fictício de 7 páginas e 7 tarefas, em duas versões com a mesma marca — mostrou que o checklist funciona como instrumento e que as barreiras cognitivas passam despercebidas pelas ferramentas automáticas: elas deram nota média 94, de 100, à versão cheia de barreiras. O efeito sobre pessoas reais ainda precisa ser testado.

## O problema de partida

A norma já existia. A prática, não. A WCAG 2.2 deixa grande parte da orientação cognitiva no nível AAA, o COGA é extenso demais para a rotina de uma sprint, e as ferramentas automáticas não encontram texto confuso, fluxo longo, prazo curto ou erro incompreensível. A tese do projeto era que **a lacuna não é de norma, é de tradução**.

## O que foi entregue

| Entrega | Onde ver |
|---|---|
| **5 princípios** — Clareza, Leveza, Apoio à memória, Ritmo e Orientação | [Princípios](principios/index.md) |
| **9 perfis por dificuldade**, não por diagnóstico, cada um com cena, barreiras, teste e código (36 trechos) | [Perfis](perfis/index.md) |
| **Base normativa organizada**: 46 critérios da WCAG 2.2 ligados à cognição, os 58 padrões do COGA traduzidos e uma matriz que liga tudo | [Normas](normas/index.md) |
| **Revisão de literatura** com 20 referências comentadas, conferidas na fonte | [Revisão de literatura](literatura.md) |
| **Checklist de 30 itens**, cada um ligado à norma e à evidência que o sustenta, e **rubrica de 0 a 4** | [Checklist](checklist.md) · [Avaliação](avaliacao.md) |
| **Avaliação analítica**: portal fictício de clínica com 7 páginas e 7 tarefas, em duas versões com a mesma marca, medido com três ferramentas automáticas (axe-core, HTML_CodeSniffer e Lighthouse), 34 testes por tarefa, o checklist e a rubrica | [Resultados](resultados.md) · [Portal de exemplo](portal-de-exemplo/index.html) |
| **Site acessível**, sem violações no axe-core (WCAG 2.2 A/AA) nos temas claro e escuro | Este site |

## O que a avaliação mostrou

1. **As ferramentas automáticas não bastam.** Lighthouse, axe-core e HTML_CodeSniffer deram nota média 94 à versão com barreiras e só apontaram contraste, nome acessível e alvo pequeno. O checklist do CLARO encontrou 29 itens não atendidos, e os testes por tarefa mostraram perda de dados, códigos que expiram, cancelamento sem volta e resultado de exame indicado só por cor.
2. **O checklist separa um serviço com barreiras de um serviço ajustado — e encontra falhas até no ajustado.** 1 de 30 itens atendidos na versão com barreiras, 29 de 30 na versão com o CLARO. A falha que resta (nível de leitura não conferido com o público) foi encontrada pelo próprio checklist, assim como a do login sem indicação de etapa, corrigida nesta versão.
3. **Mudanças simples resolvem barreiras graves.** Guardar o rascunho, tirar o limite de tempo, aceitar o CPF com ou sem pontos e mostrar o valor em reais não exigem tecnologia nova nem mudança de visual — exigem decisão.
4. **Boa parte do checklist pode ser automatizada.** 34 testes por script cobriram perda de dados, limites de tempo, mudanças sem ação, confirmação antes de ações destrutivas, siglas sem explicação e status só por cor.

## O que a revisão de literatura mostrou

- A evidência empírica sobre acessibilidade cognitiva na web ainda é pequena: só **5 dos 30 itens** do checklist se apoiam em experimentos com pessoas.
- Alguns consensos merecem cuidado. Em textos de leitura fácil, retomadas que obrigam a voltar no texto atrapalharam mais do que frases longas, e o índice de legibilidade sozinho não previu compreensão.
- A Lei nº 15.263/2025, de Linguagem Simples, já torna obrigatórias no setor público várias práticas do princípio Clareza.

## Decisões que marcaram o projeto

- **Dificuldade, e não diagnóstico.** Dificuldade de atenção, por exemplo, aparece em muitas condições e em qualquer pessoa cansada ou interrompida. Organizar o guia por dificuldade torna-o aplicável sem saber o diagnóstico de ninguém — e segue a mesma lógica do COGA e do Censo.
- **Honestidade sobre a evidência.** Cada item do checklist diz em que se apoia, e os limites da avaliação estão declarados.

## Limitações

- A avaliação foi feita por **um único avaliador**, que também construiu as duas versões e escreveu os testes.
- **Nenhuma pessoa usou as versões**: não há dados de tempo, erros, abandono ou carga cognitiva percebida.
- O portal de exemplo é **fictício**: a versão com barreiras foi montada para reunir barreiras comuns, não copiada de um serviço real.
- A revisão de literatura é **narrativa**, e há pouca pesquisa brasileira sobre o tema.

## Trabalho futuro

O plano original de avaliação continua válido e fica pronto para ser executado com o [kit de avaliação](avaliacao.md#kit-de-avaliacao):

1. **Auditoria de 5 serviços reais** (gov.br, matrícula escolar, agendamento de saúde, banco e e-commerce), com **dois avaliadores independentes**, para medir a concordância entre eles e achar itens ambíguos.
2. **Teste com pessoas**: piloto com colegas e, depois da aprovação do Comitê de Ética, o estudo com 12 participantes recrutados por dificuldade relatada, comparando a versão com barreiras e a versão com o CLARO.
3. **Validar o item C6 com o público**: conferir a compreensão dos textos com pessoas, como pede a Lei de Linguagem Simples.
4. **Automatizar o que for possível** do checklist em testes de integração contínua.
5. **Biblioteca de componentes** a partir dos 36 trechos de código, e mapeamento do checklist para a ABNT NBR 17225.

!!! quote ""
    Acessibilidade cognitiva não é fazer menos. É tirar o que estava no caminho.
