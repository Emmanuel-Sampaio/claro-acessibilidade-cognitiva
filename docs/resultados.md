---
title: Resultados da avaliação
description: Avaliação analítica do CLARO — a mesma tarefa em duas versões, medida com o checklist, a rubrica e testes automatizados.
---

# Resultados da avaliação

**Aplicar o CLARO a uma tarefa de agendamento levou o checklist de 5 para 29 itens atendidos e eliminou as perdas de dados medidas — e o verificador automático de acessibilidade só encontrou 1 problema na versão original, que tinha dezenas de barreiras cognitivas.** Esse último resultado é a principal evidência a favor da tese do projeto: as barreiras cognitivas passam despercebidas pelas ferramentas.

## Como a avaliação foi feita

O plano previa auditar 5 serviços reais com dois avaliadores e fazer um teste piloto com colegas. Sem tempo para envolver outras pessoas antes da entrega final, ele foi substituído por uma **avaliação analítica**, feita pelo autor:

1. **Uma tarefa, duas versões.** Um agendamento de consulta numa clínica fictícia:
    - a [versão original](demo/original.html) reúne, de propósito, barreiras comuns em serviços reais;
    - a [versão ajustada](demo/ajustada.html) faz a mesma tarefa aplicando os princípios e o checklist do CLARO.
2. **Checklist e rubrica.** As duas versões foram pontuadas item a item, com justificativa ([planilha da pontuação](assets/avaliacao-demo-checklist.csv)).
3. **Medidas automatizadas.** Um script com navegador automatizado (Playwright) fez a tarefa nas duas versões e mediu o que não depende de opinião: violações do axe-core (WCAG 2.2 A/AA), campos por tela, mudanças na tela sem ação da pessoa, dados mantidos depois de 3 minutos parado e depois de recarregar, aceitação do CPF sem pontos, mensagens de erro e permanência da confirmação. O script está no repositório (`avaliacao/medir.py`) e os números brutos em [avaliacao-demo-medidas.json](assets/avaliacao-demo-medidas.json).
4. **Legibilidade.** Índice de Flesch adaptado ao português ([Martins et al., 1996](literatura.md#leitura-e-linguagem)) no texto de abertura de cada versão, com sílabas contadas de forma aproximada.

## Medidas

| Medida | Versão original | Versão ajustada |
|---|---|---|
| Violações do axe-core (WCAG 2.2 A/AA) | 1 regra (contraste) | 0 |
| Campos na tela mais cheia | 17 | 4 |
| Dados que a pessoa precisa informar | 16 | 7 |
| Mudanças na tela em 7 s, sem ação da pessoa | 10 (carrossel e pop-up) | 0 |
| Campos mantidos depois de 3 min parado | 0 de 3 | 3 de 3 |
| Campos mantidos depois de recarregar a página | 0 de 3 | 3 de 3 |
| CPF digitado sem pontos é aceito | não | sim |
| Campos com erro que têm texto dizendo como corrigir | 0 de 16 | todos |
| Valor a pagar informado em reais | não ("30% sobre o valor de referência") | sim ("R$ 45,00 no dia") |
| Confirmação ainda visível 4 s depois | não | sim |
| Legibilidade do texto de abertura (Flesch PT) | −16,7 (uma frase de 47 palavras) | 84,1 (4,6 palavras por frase) |

Exemplo de mensagem de erro na versão ajustada: *"Atenção: o CPF tem 11 números. Você digitou 9."* — e o que foi digitado continua no campo.

## Checklist e rubrica

| Princípio | Original: itens | Original: nota | Ajustada: itens | Ajustada: nota |
|---|---|---|---|---|
| **C** Clareza | 1 de 6 | 1 · Grave | 5 de 6 | 3 · Bom |
| **L** Leveza | 1 de 6 | 1 · Grave | 6 de 6 | 4 · Exemplar |
| **A** Apoio à memória | 0 de 6 | 0 · Bloqueante | 6 de 6 | 4 · Exemplar |
| **R** Ritmo | 1 de 6 | **0 · Bloqueante** | 6 de 6 | 4 · Exemplar |
| **O** Orientação | 2 de 6 | 1 · Grave | 6 de 6 | 4 · Exemplar |
| **Total** | **5 de 30** | | **29 de 30** | |

- **Ritmo zerado pela regra do bloqueio:** a versão original apaga o formulário quando a sessão de 3 minutos acaba, sem aviso. Quem precisa de mais tempo para preencher 16 dados não consegue concluir a tarefa.
- **O item que a versão ajustada não atende (C6):** o texto tem linhas curtas e boa pontuação no índice de Flesch, mas o checklist exige que o nível de leitura seja **conferido com pessoas do público** — e isso não foi feito. A própria revisão de literatura mostra que o índice sozinho não prevê compreensão ([Fajardo et al., 2014](literatura.md#leitura-e-linguagem)).
- Itens marcados como "não se aplica" (por exemplo, R5: não há áudio nem vídeo) contam como atendidos, como o checklist orienta.

## O que os resultados mostram

1. **As ferramentas automáticas não veem barreiras cognitivas.** A versão original teve 1 violação no axe-core e 25 itens do checklist não atendidos. É a lacuna descrita em [O problema](problema.md), agora medida.
2. **O checklist funciona como instrumento.** Os 30 itens puderam ser aplicados a uma tarefa concreta, cada um com uma justificativa verificável, e a rubrica separou com clareza as duas versões.
3. **Parte do checklist pode ser verificada por script.** Perda de dados, mudanças sem ação, tempo, formatos aceitos e permanência das mensagens foram medidos de forma automática — um caminho para levar o CLARO a testes de integração contínua.
4. **O que não dá para medir sem pessoas continua em aberto.** Compreensão real, esforço percebido e tempo de conclusão só aparecem em testes com usuários.

## Limitações

!!! warning "Leia os resultados com estas ressalvas"
    - **Um único avaliador, que também construiu as duas versões.** As medidas automatizadas reduzem esse viés, mas não o eliminam. A versão original foi montada para reunir barreiras comuns, não copiada de um serviço real.
    - **Nenhuma pessoa usou as versões.** A avaliação mostra que a versão ajustada cumpre o checklist, não que ela reduz tempo, erros ou abandono. A [hipótese do projeto](avaliacao.md#hipotese-a-testar) continua por testar.
    - **Uma tarefa só.** Agendamento de consulta não representa todos os serviços.
    - **Legibilidade aproximada.** As sílabas foram contadas por grupos de vogais; o índice serve para comparar as duas versões, não como valor absoluto.

Os próximos passos para superar essas limitações estão na [conclusão](conclusao.md#trabalho-futuro).
