# CLARO

**Framework de boas práticas para acessibilidade cognitiva e de aprendizagem.**

Um guia em português para times de produto traduzirem o W3C COGA e a WCAG 2.2 em decisões concretas de design, conteúdo e código, organizado por **dificuldade** (atenção, memória, leitura…), e não por diagnóstico.

- 📖 **Site:** <https://emmanuel-sampaio.github.io/claro-acessibilidade-cognitiva/>
- 🧪 **Demonstração (o mesmo portal em duas versões):** <https://emmanuel-sampaio.github.io/claro-acessibilidade-cognitiva/demo/>
- 📊 **Resultados da avaliação:** <https://emmanuel-sampaio.github.io/claro-acessibilidade-cognitiva/resultados/>

| | Princípio | Em uma frase |
|---|---|---|
| **C** | Clareza | Linguagem simples e direta. |
| **L** | Leveza | Uma tarefa por tela. |
| **A** | Apoio à memória | Nada de decorar. |
| **R** | Ritmo | A pessoa controla o tempo. |
| **O** | Orientação | Onde estou, o que fazer, como desfazer. |

## Onde fica cada coisa

```text
claro-acessibilidade-cognitiva/
│
├── documentacao/          O SITE: todo o texto do CLARO, em Markdown
│   ├── index.md             página inicial
│   ├── principios/          os 5 princípios
│   ├── perfis/              os 9 perfis por dificuldade, com código de exemplo
│   ├── normas/              WCAG 2.2, COGA e a matriz que liga tudo
│   ├── checklist.md         checklist de 30 itens
│   ├── avaliacao.md         método, rubrica e kit de avaliação
│   ├── resultados.md        resultados da avaliação
│   ├── conclusao.md         conclusão do projeto
│   ├── arquivos/            arquivos para baixar (pitch em PDF, planilha do kit)
│   └── tema/                ajustes de visual e acessibilidade do site (CSS e JS)
│
├── demonstracao/          O PORTAL DE DEMONSTRAÇÃO (Clínica Exemplo, fictícia)
│   ├── original/            versão COM barreiras: páginas, estilo e lógica (js/)
│   ├── ajustada/            versão ajustada pelo CLARO: páginas, estilo e lógica (js/)
│   ├── compartilhado/       o que as duas versões usam: estilo base, fontes, marca
│   ├── modelos/             pedaços repetidos (cabeçalho, rodapé, ícones)
│   ├── apresentacao/        a página que apresenta as duas versões
│   └── gerar.py             monta tudo em documentacao/demo/
│
├── avaliacao/             A AVALIAÇÃO: scripts que medem as duas versões
│   ├── medir.py             34 testes por tarefa + axe-core, HTML_CodeSniffer e Lighthouse
│   ├── resumir.py           transforma as medidas em tabelas
│   └── resultados/          medidas, dados por página e pontuação do checklist
│
├── relatorios/            ENTREGAS DA DISCIPLINA
│   ├── 2a-entrega/          relatório de progresso (LaTeX e PDF)
│   ├── entrega-final/       relatório final (LaTeX, PDF e figuras)
│   └── apresentacao-final/  slides da entrega final (PDF e fonte em HTML)
│
├── ferramentas/           ajuste de acessibilidade aplicado ao site na construção
├── mkdocs.yml             configuração do site
├── requirements.txt       dependências do site
└── .github/workflows/     publicação automática no GitHub Pages
```

Cada pasta principal tem um `README.md` explicando o que tem dentro e como usar.

## Como as peças se ligam

```text
demonstracao/  ──gerar.py──▶  documentacao/demo/  ──mkdocs──▶  site no GitHub Pages
                                     │
                                     └──avaliacao/medir.py──▶  avaliacao/resultados/  ──▶  documentacao/resultados.md
```

- O texto do site é escrito em `documentacao/`.
- O portal de demonstração é escrito em `demonstracao/` e montado por `gerar.py`. A pasta `documentacao/demo/` é gerada e **não fica no repositório**.
- A avaliação mede o portal montado e grava os números em `avaliacao/resultados/`. Os números de `documentacao/resultados.md` e dos relatórios vêm de lá.

## Rodar localmente

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python demonstracao/gerar.py       # monta o portal de demonstração
mkdocs serve                       # abre o site em http://127.0.0.1:8000
```

Para refazer a avaliação, veja [`avaliacao/README.md`](avaliacao/README.md).

## Publicação

Cada push na branch `main` monta a demonstração e publica o site no GitHub Pages ([`.github/workflows/publicar-site.yml`](.github/workflows/publicar-site.yml)).

## Status

Versão **1.0.0**, entrega final da disciplina *Tópicos em Acessibilidade Digital* (UFC, 2026.2). Veja o [CHANGELOG](CHANGELOG.md).

## Licença

- Conteúdo: [CC BY 4.0](LICENSE)
- Código: MIT
- Fontes da demonstração: Fraunces, Figtree e Atkinson Hyperlegible (SIL Open Font License); ícones: Lucide (ISC)
