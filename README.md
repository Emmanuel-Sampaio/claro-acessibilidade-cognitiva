# CLARO — acessibilidade cognitiva na prática

Guia em português que traduz a WCAG 2.2 e o W3C COGA em decisões de design, conteúdo e código, organizado por **dificuldade** (atenção, memória, leitura…), e não por diagnóstico.

- **Site do guia:** <https://emmanuel-sampaio.github.io/claro-acessibilidade-cognitiva/>
- **Portal de exemplo** (a mesma clínica fictícia, com barreiras e com o CLARO): <https://emmanuel-sampaio.github.io/claro-acessibilidade-cognitiva/portal-de-exemplo/>
- **Resultados da avaliação:** <https://emmanuel-sampaio.github.io/claro-acessibilidade-cognitiva/resultados/>

## O que tem em cada pasta

| Pasta | O que é |
|---|---|
| [`site/`](site/) | **O texto do guia**, que vira o site: princípios, perfis por dificuldade, normas, checklist, avaliação, resultados e conclusão. É a única pasta com arquivos `.md`: cada um é uma página do site. |
| [`portal-de-exemplo/`](portal-de-exemplo/) | **O código da clínica fictícia** usada na avaliação, em duas versões que fazem as mesmas 7 tarefas. |
| [`avaliacao/`](avaliacao/) | **Os scripts que medem as duas versões** e os resultados que eles produziram. |
| [`relatorios/`](relatorios/) | **As entregas da disciplina**: relatório da 2ª entrega, relatório final e slides da apresentação final. |
| [`configuracao-do-site/`](configuracao-do-site/) | Um ajuste de acessibilidade aplicado ao site quando ele é construído. |

Na raiz ficam só a configuração do site (`mkdocs.yml`), as dependências (`requirements.txt`) e a licença.

### Portal de exemplo

```text
portal-de-exemplo/
├── versao-com-barreiras/   a clínica com barreiras cognitivas comuns em serviços reais, de propósito
│   ├── paginas/              o conteúdo de cada página (HTML)
│   ├── logica/               o que cada página faz (JavaScript, um arquivo por página, com o mesmo nome)
│   └── estilo.css            o visual próprio desta versão
├── versao-com-claro/       a mesma clínica, aplicando o CLARO (mesma organização; logica/comum.js tem as funções de todas as páginas)
├── comum-as-duas-versoes/  marca, cores e componentes (base.css), fontes e capturas de tela
├── partes-repetidas/       cabeçalhos, rodapés, faixa do topo, ilustração e ícones, escritos uma vez só
├── pagina-de-entrada/      a página que apresenta as duas versões
└── montar_portal.py        junta tudo isso e monta o portal dentro do site
```

As 7 páginas, com o mesmo nome em `paginas/` e `logica/`: `index` (início), `entrar`, `agendar` (marcar consulta), `consultas` (cancelar), `exame` (resultado de exame, sem lógica), `pagamento` e `atendimento`.

**Para testar o login:** o código do SMS é **482913**. Na versão com o CLARO, vale qualquer CPF e senha. Na versão com barreiras, o CPF precisa de pontos e traço (`123.456.789-09`), a senha de pelo menos 4 caracteres e o CAPTCHA, de maiúsculas e minúsculas certas (a primeira imagem é `x7Kp2`).

### Avaliação

| Arquivo | O que faz |
|---|---|
| `avaliacao/medir.py` | Roda os 34 testes por tarefa e as ferramentas axe-core, HTML_CodeSniffer e Lighthouse nas duas versões |
| `avaliacao/resumir.py` | Transforma as medidas nas tabelas do site e dos relatórios |
| `avaliacao/resultados/` | `medidas.json` (tudo o que foi medido), `resumo.json`, `dados-por-pagina.csv` e `checklist-pontuacao.csv` (os 30 itens, com justificativa) |

Resultado: a versão com barreiras teve nota média 94 no Lighthouse e passou em **0 de 34** testes; a versão com o CLARO teve nota 100 e passou em **34 de 34**.

## Como rodar

```bash
pip install -r requirements.txt
python3 portal-de-exemplo/montar_portal.py     # monta o portal de exemplo dentro de site/
mkdocs serve                                   # abre o site em http://127.0.0.1:8000
```

Para refazer a avaliação:

```bash
pip install -r avaliacao/requirements.txt && python3 -m playwright install chromium
npm install --prefix avaliacao                 # axe-core, HTML_CodeSniffer e Lighthouse
python3 avaliacao/medir.py                     # uns 4 minutos
python3 avaliacao/resumir.py
```

Para gerar os relatórios: `xelatex relatorio-final.tex` (duas vezes) dentro de `relatorios/entrega-final/`.

## Publicação

Cada envio para a branch `main` monta o portal de exemplo e publica o site no GitHub Pages (`.github/workflows/publicar-site.yml`). O histórico de versões está na página [Histórico de versões](https://emmanuel-sampaio.github.io/claro-acessibilidade-cognitiva/historico/).

## Licença

Conteúdo sob [CC BY 4.0](LICENSE); código sob MIT. Fontes do portal de exemplo: Fraunces, Figtree e Atkinson Hyperlegible (SIL Open Font License); ícones: Lucide (ISC). Disciplina *Tópicos em Acessibilidade Digital*, UFC, 2026.2.
