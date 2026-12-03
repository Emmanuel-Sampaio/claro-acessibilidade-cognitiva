# CLARO — acessibilidade cognitiva na prática

Guia em português que traduz a WCAG 2.2 e o W3C COGA em decisões de design, conteúdo e código, organizado por **dificuldade** (atenção, memória, leitura…), e não por diagnóstico.

- **Site:** <https://emmanuel-sampaio.github.io/claro-acessibilidade-cognitiva/>
- **Protótipo** (a mesma clínica fictícia, na versão padrão e na adaptada): <https://emmanuel-sampaio.github.io/claro-acessibilidade-cognitiva/Prototipo/>
- **Resultados:** <https://emmanuel-sampaio.github.io/claro-acessibilidade-cognitiva/resultados/>

## Pastas

| Pasta | O que tem |
|---|---|
| [`CLARO/`](CLARO/) | O texto do guia. Cada arquivo `.md` é uma página do site. |
| [`Prototipo/`](Prototipo/) | O site fictício da Clínica Exemplo, usado para testar o CLARO, em duas versões. |
| [`Métricas/`](Métricas/) | Os scripts que medem as duas versões e os resultados. |
| [`Entregas/`](Entregas/) | Relatórios e slides da disciplina: `Parcial/`, `Final/` e `Slides/`. |
| [`Configuração/`](Configuração/) | Um ajuste de acessibilidade aplicado ao site quando ele é construído. |

## Protótipo

```text
Prototipo/
├── Padrao/       versão padrão: como muitos sites são feitos hoje, com barreiras cognitivas
│   ├── Paginas/    o HTML de cada página
│   ├── Scripts/    o JavaScript de cada página (mesmo nome da página)
│   └── Estilos/    o CSS da versão
├── Adaptada/     a mesma clínica, adaptada com o CLARO (mesma organização)
├── Componentes/  cabeçalho, rodapé, faixa do topo, ilustração e ícones
├── Comum/        o que as duas versões usam: estilo base, fontes, marca e capturas de tela
├── Inicio/       a página que apresenta as duas versões
└── montar.py     junta tudo e coloca o protótipo dentro do site
```

As 7 páginas têm o mesmo nome em `Paginas/` e em `Scripts/`: `index` (início), `entrar`, `agendar`, `consultas`, `exame`, `pagamento` e `atendimento`.

**Login:** o código do SMS é **482913**. Na versão adaptada vale qualquer CPF e senha. Na versão padrão, o CPF precisa de pontos e traço (`123.456.789-09`), a senha de pelo menos 4 caracteres e o CAPTCHA, de maiúsculas e minúsculas certas (a primeira imagem é `x7Kp2`).

## Métricas

| Arquivo | O que faz |
|---|---|
| `medir.py` | Roda os 34 testes por tarefa e as ferramentas axe-core, HTML_CodeSniffer e Lighthouse nas duas versões |
| `resumir.py` | Transforma as medidas nas tabelas do site e do relatório |
| `Resultados/` | `medidas.json`, `resumo.json`, `paginas.csv` (uma linha por página) e `checklist.csv` (os 30 itens, com justificativa) |

Versão padrão: nota média 94 no Lighthouse e **0 de 34** testes. Versão adaptada: nota 100 e **34 de 34**.

## Como rodar

```bash
pip install -r requirements.txt
python3 Prototipo/montar.py     # coloca o protótipo dentro de CLARO/
mkdocs serve                    # abre o site em http://127.0.0.1:8000
```

Métricas:

```bash
pip install -r Métricas/requirements.txt && python3 -m playwright install chromium
npm install --prefix Métricas
python3 Métricas/medir.py && python3 Métricas/resumir.py
```

Relatórios: `xelatex relatorio.tex` (duas vezes) dentro de `Entregas/Final/` ou `Entregas/Parcial/`.

Cada envio para a branch `main` publica o site no GitHub Pages (`.github/workflows/publicar.yml`). O histórico de versões está no [site](https://emmanuel-sampaio.github.io/claro-acessibilidade-cognitiva/historico/).

## Licença

Conteúdo sob [CC BY 4.0](LICENSE); código sob MIT. Fontes do protótipo: Fraunces, Figtree e Atkinson Hyperlegible (SIL Open Font License); ícones: Lucide (ISC). Disciplina *Tópicos em Acessibilidade Digital*, UFC, 2026.2.
