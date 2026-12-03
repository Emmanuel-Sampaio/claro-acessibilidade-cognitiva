# Avaliação analítica

Scripts que medem as duas versões do [portal de demonstração](../demonstracao/) e os resultados que eles produziram. A análise está em [Resultados da avaliação](https://emmanuel-sampaio.github.io/claro-acessibilidade-cognitiva/resultados/).

## O que é medido

1. **Dados de acessibilidade por página**, com três ferramentas automáticas (critérios A e AA da WCAG):
   axe-core, HTML_CodeSniffer e a nota de acessibilidade do Lighthouse.
2. **34 testes por tarefa**: o script faz cada tarefa como uma pessoa faria (preenche, espera, recarrega, cancela) e registra o que acontece. O relógio do navegador é controlado para simular esperas de minutos.
3. **Checklist de 30 itens**: pontuado à mão, item a item, com justificativa (`resultados/checklist-pontuacao.csv`).

## Arquivos

| Arquivo | O que é |
|---|---|
| `medir.py` | Mede as duas versões e grava `resultados/medidas.json` |
| `resumir.py` | Transforma as medidas em tabelas: `resultados/resumo.json` e `resultados/dados-por-pagina.csv` |
| `resultados/medidas.json` | Tudo o que foi medido, por versão e por página |
| `resultados/resumo.json` | Os 34 testes (passou ou não, com o valor medido) e o resumo por página |
| `resultados/dados-por-pagina.csv` | Uma linha por página e versão: Lighthouse, axe-core, HTML_CodeSniffer, testes reprovados, menor fonte, controles só com ícone |
| `resultados/checklist-pontuacao.csv` | Os 30 itens do checklist nas duas versões, com justificativa |
| `requirements.txt`, `package.json` | Dependências (Python e Node) |

## Como refazer

Da raiz do repositório:

```bash
pip install -r avaliacao/requirements.txt
python3 -m playwright install chromium
npm install --prefix avaliacao          # axe-core, HTML_CodeSniffer e Lighthouse

python3 demonstracao/gerar.py           # monta as páginas
python3 avaliacao/medir.py              # leva uns 4 minutos
python3 avaliacao/resumir.py            # imprime as tabelas
```

O `medir.py` sobe sozinho um servidor local para as páginas. O Lighthouse usa o Chrome instalado no computador; para indicar outro, use a variável `CHROME_PATH`.

## Resultado em uma linha

Versão original: nota média 94 no Lighthouse, 71 problemas técnicos no axe-core, **0 de 34** testes e 1 de 30 itens do checklist. Versão ajustada: nota 100, nenhum problema, **34 de 34** testes e 29 de 30 itens.
