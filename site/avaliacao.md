---
title: Avaliação
description: Como avaliar o CLARO — a avaliação analítica feita na entrega final, a rubrica de 0 a 4 e o kit para auditoria e testes com pessoas.
---

# Como sabemos que funciona

Na entrega final (3 de dezembro de 2026), o CLARO foi avaliado de forma **analítica**: um portal fictício de clínica, com 7 páginas e 7 tarefas, em duas versões com a mesma marca, medido com três ferramentas automáticas, 34 testes por tarefa, o checklist e a rubrica. Os resultados estão em [Resultados da avaliação](resultados.md).

A auditoria com dois avaliadores e os testes com pessoas, previstos no plano, não couberam no prazo — eles dependem de outras pessoas. Ficaram como [trabalho futuro](conclusao.md#trabalho-futuro), com o método e o [kit](#kit-de-avaliacao) prontos nesta página.

<div class="claro-timeline">
  <div><strong>Feito · 03/12</strong>Avaliação analítica: portal em duas versões, 34 testes</div>
  <div><strong>Próximo</strong>Auditoria de 5 serviços com 2 avaliadores</div>
  <div><strong>Depois</strong>Teste piloto com colegas</div>
  <div><strong>Depois</strong>Estudo com 12 pessoas, após o Comitê de Ética</div>
</div>

## Auditoria de serviços (trabalho futuro)

Auditoria CLARO em **5 serviços digitais brasileiros de alto uso**, feita por **dois avaliadores de forma independente**. Onde as notas divergirem em mais de 1 ponto, os dois revisam a evidência juntos e registram o motivo da divergência — isso também mostra quais itens do checklist estão ambíguos.

| Categoria | Tarefa sugerida para auditar |
|---|---|
| gov.br | Entrar na conta e emitir um documento |
| Matrícula escolar | Fazer a inscrição de um estudante |
| Agendamento de saúde | Marcar uma consulta |
| Banco | Fazer um Pix para um contato novo |
| E-commerce | Comprar um produto como visitante |

Cada serviço recebe uma **nota de 0 a 4 por princípio**, com evidência em print.

### Rubrica de pontuação

| Nota | Nível | Descrição | Referência no checklist |
|---|---|---|---|
| **4** | Exemplar | Todos os itens atendidos, com evidência | 6 de 6 itens |
| **3** | Bom | Atritos pontuais, nenhum impede a tarefa | 5 de 6 itens |
| **2** | Parcial | Atritos frequentes; a tarefa exige esforço extra | 3 ou 4 itens |
| **1** | Grave | A tarefa só é concluída com ajuda ou muita persistência | 1 ou 2 itens |
| **0** | Bloqueante | A tarefa não pode ser concluída por causa deste princípio | 0 itens, ou qualquer bloqueio |

!!! note "Regra do bloqueio"
    Uma única barreira que impede a conclusão da tarefa zera a nota daquele princípio, não importa quantos itens estejam atendidos.

**Kit de avaliação:** [baixe o modelo de planilha (CSV)](arquivos/kit-avaliacao-claro.csv). Abre no Excel, no Google Planilhas ou no LibreOffice.

## Teste piloto (trabalho futuro)

**3 a 5 colegas voluntários** fazem a mesma tarefa na **versão com barreiras** de um dos serviços auditados e numa **versão com o CLARO** pelo CLARO (um protótipo em HTML), alternando a ordem entre as pessoas.

O piloto **não pretende provar a hipótese**: com poucas pessoas e sem seleção por dificuldade, ele testa o procedimento — o roteiro, o protótipo, as métricas e o tempo de cada sessão — para que o estudo completo comece sem surpresas.

- Sem nome, sem dados de saúde e sem perguntas sobre dificuldades ou diagnósticos.
- Consentimento por escrito, num termo curto em linguagem simples.
- Antes de começar, confirmar com o professor da disciplina se o piloto precisa passar pelo Comitê de Ética.

As métricas são as mesmas do estudo completo (tabela abaixo).

## Estudo completo (trabalho futuro)

**12 participantes** executam a mesma tarefa na **versão com barreiras** e na **versão com o CLARO** pelo CLARO, depois da aprovação do Comitê de Ética em Pesquisa.

A seleção é feita pela **dificuldade relatada**, não por diagnóstico, com pelo menos uma pessoa para cada um dos [nove perfis](perfis/index.md). Ninguém precisa apresentar laudo. A triagem segue o modelo das perguntas do [Grupo de Washington](literatura.md#normas-politicas-e-documentos-tecnicos) — as mesmas que inspiram o Censo — com respostas de "nenhuma dificuldade" a "não consegue de jeito nenhum" (por exemplo: "Você tem dificuldade para lembrar ou se concentrar?"). Como uma pessoa costuma ter mais de uma dificuldade, os resultados também são analisados por perfil.

| Métrica | Como medir | Direção esperada |
|---|---|---|
| Taxa de conclusão | Concluiu a tarefa sem ajuda? | ↑ |
| Tempo | Do início da tarefa até a conclusão | ↓ |
| Erros | Ações erradas ou corrigidas | ↓ |
| Pedidos de ajuda | Quantas vezes pediu ajuda à pessoa moderadora | ↓ |
| Carga cognitiva percebida | Questionário NASA-TLX após cada versão | ↓ |

??? info "Sobre o NASA-TLX"
    O NASA Task Load Index é um questionário de carga de trabalho com seis dimensões: demanda mental, demanda física, demanda temporal, desempenho, esforço e frustração. É amplamente usado em estudos de usabilidade e fatores humanos. Para este público, recomenda-se ler as perguntas em voz alta e usar uma escala visual.

!!! warning "Ética em pesquisa"
    Pesquisa com pessoas exige Termo de Consentimento Livre e Esclarecido em linguagem simples e, quando aplicável, aprovação do Comitê de Ética em Pesquisa da instituição. Alternar a ordem das versões entre participantes ajuda a reduzir o efeito de aprendizado.

## Kit de avaliação

Tudo o que é preciso para repetir a avaliação ou fazer a auditoria e os testes.

| Peça | Para que serve |
|---|---|
| [Planilha de auditoria (CSV)](arquivos/kit-avaliacao-claro.csv) | Nota de 0 a 4 por princípio, por serviço, com evidência |
| [Pontuação do portal de exemplo (CSV)](https://github.com/Emmanuel-Sampaio/claro-acessibilidade-cognitiva/blob/main/avaliacao/resultados/checklist-pontuacao.csv) | Exemplo preenchido: os 30 itens nas duas versões, com justificativa |
| [Portal da Clínica Exemplo](portal-de-exemplo/index.html): versões com barreiras e com o CLARO | Material para o teste com pessoas: 7 páginas e 7 tarefas |
| [Pasta `avaliacao/`](https://github.com/Emmanuel-Sampaio/claro-acessibilidade-cognitiva/tree/main/avaliacao) do repositório: `medir.py` e `resumir.py` | Os 34 testes por tarefa e os dados de acessibilidade por página (axe-core, HTML_CodeSniffer e Lighthouse) |
| Roteiro, triagem e termo | Abaixo |

??? note "Roteiro de auditoria (por serviço)"
    1. Escolha uma tarefa real e de ponta a ponta (ex.: marcar uma consulta).
    2. Faça a tarefa uma vez sem avaliar, para conhecer o caminho.
    3. Faça de novo com o checklist aberto. Para cada item: atende, não atende ou não se aplica, com um print e uma frase de justificativa.
    4. Rode os testes simples dos perfis: interrupção (sair 2 min e voltar), calma (deixar cada tela parada 2 min), tons de cinza, recarregar no meio.
    5. Calcule a nota de cada princípio pela rubrica e aplique a regra do bloqueio.
    6. Com dois avaliadores: compare as notas e discuta as que divergirem em mais de 1 ponto.

??? note "Roteiro do teste com pessoas"
    1. Leia o termo de consentimento em voz alta e tire as dúvidas.
    2. Faça a triagem (abaixo), se for o estudo completo.
    3. Peça a mesma tarefa nas duas versões, alternando qual vem primeiro.
    4. Não ajude, a não ser que a pessoa peça. Anote: concluiu ou não, tempo, erros e pedidos de ajuda.
    5. Depois de cada versão, aplique o NASA-TLX, lendo as perguntas em voz alta.
    6. No fim, pergunte: "Qual das duas foi mais fácil? Por quê?"

??? note "Triagem por dificuldade (modelo do Grupo de Washington)"
    Para cada pergunta, a resposta é: **nenhuma dificuldade**, **alguma dificuldade**, **muita dificuldade** ou **não consegue de jeito nenhum**.

    - Você tem dificuldade para lembrar ou se concentrar?
    - Você tem dificuldade para ler um texto e entender o que ele diz?
    - Você tem dificuldade para fazer contas ou entender valores e datas?
    - Você tem dificuldade para se comunicar, por exemplo, para entender os outros ou ser entendido?
    - Você se cansa mentalmente muito rápido ao fazer tarefas no celular ou no computador?

    A primeira e a quarta perguntas vêm do conjunto curto do Grupo de Washington. As outras três foram criadas para os perfis do CLARO e ainda precisam ser validadas.

??? note "Termo de consentimento (modelo em linguagem simples)"
    **Convite.** Você está convidado a testar duas versões do site de uma clínica de mentira. Queremos saber qual é mais fácil de usar.

    **O que você vai fazer.** Algumas tarefas simples, como marcar uma consulta e ver um resultado de exame, em cada versão. Leva cerca de 30 minutos.

    **O que vamos anotar.** O tempo, se você precisou de ajuda e o que achou. Não vamos anotar seu nome.

    **Você pode parar.** A qualquer momento, sem dar motivo e sem nenhum prejuízo.

    **Riscos.** Você pode se cansar ou se irritar com a versão mais difícil. Se isso acontecer, podemos parar.

    **Contato.** [nome e e-mail do pesquisador]

    Eu entendi e aceito participar: ______________________ Data: ___/___/______

## Hipótese a testar

!!! abstract "Hipótese"
    Aplicar o CLARO **reduz tempo de conclusão e abandono** para quem tem dificuldades cognitivas **sem prejudicar** quem não tem.

É o mesmo efeito da rampa na calçada: feita para a cadeira de rodas, serve ao carrinho de bebê, à mala de viagem e a quem está com o pé machucado.
