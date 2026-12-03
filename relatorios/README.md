# Relatórios e apresentações

Entregas da disciplina *Tópicos em Acessibilidade Digital* (UFC, 2026.2).

| Pasta | Entrega | Arquivos |
|---|---|---|
| [`2a-entrega/`](2a-entrega/) | 2ª entrega parcial (versão 0.3.0, 19/11/2026) | `relatorio-2a-entrega.pdf` e a fonte em LaTeX |
| [`entrega-final/`](entrega-final/) | Entrega final (versão 1.0.0, 03/12/2026) | `relatorio-final.pdf`, a fonte em LaTeX e as figuras |
| [`apresentacao-final/`](apresentacao-final/) | Slides da entrega final | `apresentacao-final.pdf` (8 slides) e a fonte em HTML |

## Como gerar de novo

**Relatórios** (LaTeX, com XeLaTeX e as fontes Inter e DejaVu Sans Mono):

```bash
cd relatorios/entrega-final
xelatex relatorio-final.tex && xelatex relatorio-final.tex
```

**Apresentação** (HTML de 1920×1080 por slide, impresso em PDF pelo navegador):

```bash
python3 -c "
import asyncio, pathlib
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto(pathlib.Path('relatorios/apresentacao-final/apresentacao.html').resolve().as_uri())
        await pg.pdf(path='relatorios/apresentacao-final/apresentacao-final.pdf', width='1920px', height='1080px', print_background=True)
        await b.close()
asyncio.run(main())"
```

Os números dos relatórios e da apresentação vêm de [`avaliacao/resultados/`](../avaliacao/resultados/).
