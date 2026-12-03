#!/usr/bin/env python3
"""Gera as páginas do portal de demonstração do CLARO (Clínica Exemplo) em docs/demo/.

Uso:  python3 demo-fonte/gerar.py

Cada arquivo em demo-fonte/original/ e demo-fonte/ajustada/ tem, na primeira linha,
<!-- titulo: ... --> e, no corpo, os marcadores:
  <!--@cabecalho-->  cabeçalho da versão (na original, a ordem do menu muda em algumas páginas)
  <!--@rodape-->     rodapé da versão
  {{i:nome}}         ícone da Lucide (ISC), em SVG embutido
  {{marca}}          símbolo da marca
  {{ilustra:N}}      ilustração decorativa (1, 2 ou 3)
"""
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent
DESTINO = RAIZ.parent / 'docs' / 'demo'
PAGINAS = ['index', 'entrar', 'agendar', 'consultas', 'exame', 'pagamento', 'atendimento']


def icone(nome, classe='ic'):
    svg = (RAIZ / 'icones' / f'{nome}.svg').read_text()
    miolo = re.search(r'<svg[^>]*>(.*)</svg>', svg, re.S).group(1)
    miolo = re.sub(r'\s+', ' ', miolo).strip()
    return (f'<svg class="{classe}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{miolo}</svg>')


MARCA = ('<svg viewBox="0 0 40 40" aria-hidden="true" focusable="false"><rect width="40" height="40" rx="12" fill="#14574b"/>'
         '<path d="M20 9c2.2 0 4 1.8 4 4v3h3c2.2 0 4 1.8 4 4s-1.8 4-4 4h-3v3c0 2.2-1.8 4-4 4s-4-1.8-4-4v-3h-3c-2.2 0-4-1.8-4-4'
         's1.8-4 4-4h3v-3c0-2.2 1.8-4 4-4z" fill="#fbf8f3"/><circle cx="20" cy="20" r="3.3" fill="#f07a55"/></svg>')


def ilustracao(n):
    """Ilustração decorativa: celular com o app da clínica e cartões flutuantes."""
    fundo, acento, extra = {
        1: ('#cdebdd', '#f07a55', ''),
        2: ('#f8c9b6', '#14574b', '<g transform="translate(372 40)"><circle cx="62" cy="62" r="62" fill="#f07a55"/>'
                                  '<text x="62" y="76" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="40" '
                                  'font-weight="700" fill="#2b1209">−20%</text></g>'),
        3: ('#c9dcef', '#f07a55', '<g transform="translate(388 56)"><rect width="104" height="104" rx="28" fill="#0f3d35"/>'
                                  '<path d="M52 30v36m0 0-14-14m14 14 14-14M34 76h36" stroke="#ffffff" stroke-width="7" '
                                  'stroke-linecap="round" stroke-linejoin="round" fill="none"/></g>'),
    }[n]
    return f'''<svg class="ilustra" viewBox="0 0 520 440" aria-hidden="true" focusable="false">
<defs><linearGradient id="arco{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{fundo}"/><stop offset=".7" stop-color="{fundo}"/><stop offset="1" stop-color="{fundo}" stop-opacity="0"/></linearGradient></defs>
<path d="M70 440V230a190 190 0 0 1 380 0v210z" fill="url(#arco{n})"/>
<circle cx="448" cy="300" r="10" fill="{acento}"/><circle cx="58" cy="96" r="7" fill="#14574b" opacity=".5"/>
<path d="M64 352c-26-58 12-116 70-126-10 58-22 98-70 126z" fill="#14574b"/>
<path d="M92 384c40-48 100-48 140-18-50 30-92 38-140 18z" fill="#2e7d6b"/>
<g transform="translate(168 52)">
<rect width="196" height="372" rx="32" fill="#0f3d35"/><rect x="10" y="10" width="176" height="352" rx="24" fill="#ffffff"/>
<rect x="73" y="20" width="50" height="8" rx="4" fill="#0f3d35" opacity=".15"/>
<rect x="26" y="48" width="96" height="11" rx="5.5" fill="#0f3d35" opacity=".85"/><rect x="26" y="67" width="64" height="8" rx="4" fill="#0f3d35" opacity=".25"/>
<rect x="22" y="92" width="152" height="104" rx="18" fill="#e8f5ee"/>
<rect x="36" y="106" width="32" height="32" rx="9" fill="#14574b"/><path d="M44 118h16M44 124h10" stroke="#ffffff" stroke-width="3" stroke-linecap="round"/>
<rect x="78" y="108" width="78" height="9" rx="4.5" fill="#0f3d35" opacity=".8"/><rect x="78" y="125" width="56" height="7" rx="3.5" fill="#0f3d35" opacity=".35"/>
<rect x="36" y="154" width="124" height="28" rx="14" fill="#14574b"/><rect x="72" y="165" width="52" height="6" rx="3" fill="#ffffff" opacity=".9"/>
<g fill="#0f3d35"><circle cx="40" cy="230" r="13" opacity=".12"/><rect x="62" y="222" width="86" height="8" rx="4" opacity=".7"/><rect x="62" y="236" width="58" height="6" rx="3" opacity=".25"/>
<circle cx="40" cy="276" r="13" opacity=".12"/><rect x="62" y="268" width="92" height="8" rx="4" opacity=".7"/><rect x="62" y="282" width="48" height="6" rx="3" opacity=".25"/>
<circle cx="40" cy="322" r="13" opacity=".12"/><rect x="62" y="314" width="72" height="8" rx="4" opacity=".7"/><rect x="62" y="328" width="60" height="6" rx="3" opacity=".25"/></g>
</g>
<g transform="translate(330 262)"><rect width="164" height="82" rx="20" fill="#ffffff" stroke="#e6dfd3"/>
<path d="M18 46h24l9-20 13 36 11-24h13l7-11h44" stroke="{acento}" stroke-width="4.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>
<g transform="translate(26 132)"><rect width="164" height="68" rx="20" fill="#ffffff" stroke="#e6dfd3"/>
<circle cx="34" cy="34" r="17" fill="#cdebdd"/><path d="M26 34l6 6 11-12" stroke="#14574b" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="60" y="24" width="78" height="8" rx="4" fill="#0f3d35" opacity=".8"/><rect x="60" y="40" width="52" height="7" rx="3.5" fill="#0f3d35" opacity=".3"/></g>
{extra}
</svg>'''


def faixa(versao, pagina):
    outra = 'ajustada' if versao == 'original' else 'original'
    selo = ('<span class="selo selo-original">Versão original: com barreiras</span>' if versao == 'original'
            else '<span class="selo selo-ajustada">Versão ajustada pelo CLARO</span>')
    return f'''<div class="faixa-demo" role="region" aria-label="Sobre esta demonstração">
<div class="container">
<span class="faixa-titulo">Demonstração do projeto CLARO · portal fictício</span>
{selo}
<span class="faixa-links"><a href="../{outra}/{pagina}.html">Ver esta página na versão {outra}</a><a href="../index.html">Sobre a demonstração</a></span>
</div>
</div>'''


# ---------------- Versão original ----------------
NAV_O = {
    'index': ('house', 'Início'), 'agendar': ('calendar-plus', 'Agendamento eletivo'), 'consultas': ('clipboard-list', 'Gestão de agendamentos'),
    'exame': ('flask-conical', 'Hub de laudos'), 'pagamento': ('wallet', 'Wallet'), 'atendimento': ('headset', 'Care Center'),
}
# A ordem do menu muda em algumas páginas (barreira O5: componentes iguais com comportamento diferente)
ORDEM_O = {
    'padrao': ['index', 'agendar', 'consultas', 'exame', 'pagamento', 'atendimento'],
    'exame': ['exame', 'index', 'pagamento', 'agendar', 'consultas', 'atendimento'],
    'atendimento': ['atendimento', 'index', 'exame', 'agendar'],
    'entrar': ['index', 'agendar', 'exame', 'pagamento', 'atendimento'],
}


def cabecalho_original(pagina):
    ordem = ORDEM_O.get(pagina, ORDEM_O['padrao'])
    ativo = {p: (' class="ativo"' if p == pagina else '') for p in ordem}
    links = '\n'.join(
        f'<a href="{p}.html" aria-label="{NAV_O[p][1]}" title="{NAV_O[p][1]}"{ativo[p]}>{icone(NAV_O[p][0])}</a>'
        for p in ordem)
    return f'''<header class="cab-o">
<div class="container">
<a class="marca" href="index.html">{MARCA}<span class="marca-texto"><b>Clínica Exemplo</b><small>Saúde integrada</small></span></a>
<nav class="nav-icones" aria-label="Menu">
{links}
</nav>
<div class="acoes-topo">
<button type="button" aria-label="Buscar">{icone('search')}</button>
<button type="button" aria-label="Notificações">{icone('bell')}<span class="badge">3</span></button>
<a class="avatar" href="entrar.html" aria-label="Minha conta">AS</a>
</div>
</div>
</header>'''


RODAPE_O = f'''<footer class="rodape-o">
<div class="container">
<div class="colunas">
<div>
<a class="marca" href="index.html">{MARCA}<span class="marca-texto"><b>Clínica Exemplo</b><small>Saúde integrada</small></span></a>
<p style="margin-top:14px;max-width:30ch">Excelência assistencial com foco na jornada do beneficiário.</p>
<div class="icones-sociais">
<a href="#" aria-label="Telefone">{icone('phone')}</a><a href="#" aria-label="E-mail">{icone('mail')}</a><a href="#" aria-label="Unidades">{icone('map-pin')}</a>
</div>
</div>
<div><h3>Institucional</h3><ul><li><a href="#">Sobre nós</a></li><li><a href="#">Corpo clínico</a></li><li><a href="#">Trabalhe conosco</a></li><li><a href="#">Imprensa</a></li></ul></div>
<div><h3>Beneficiário</h3><ul><li><a href="#">Rede credenciada</a></li><li><a href="#">Coberturas e carências</a></li><li><a href="#">Reembolso</a></li><li><a href="#">Coparticipação</a></li></ul></div>
<div><h3>Canais</h3><ul><li><a href="#">Ouvidoria</a></li><li><a href="#">SAC 0800 000 0000</a></li><li><a href="#">Central de relacionamento</a></li></ul></div>
<div><h3>Legal</h3><ul><li><a href="#">Política de privacidade</a></li><li><a href="#">Termos de uso</a></li><li><a href="#">LGPD</a></li></ul></div>
</div>
<p class="legal">© 2026 Clínica Exemplo (empresa fictícia). Registro ANS nº 00.000-0 (fictício) · CNPJ 00.000.000/0001-00 · Responsável técnico: Dr. Exemplo, CRM 00000. Central de relacionamento: 0800 000 0000 (seg. a sex., 8h às 17h). Imagens meramente ilustrativas. Condições sujeitas a alteração sem aviso prévio.</p>
</div>
</footer>'''

# ---------------- Versão ajustada ----------------
NAV_A = [('index', 'house', 'Início'), ('agendar', 'calendar-plus', 'Marcar consulta'), ('consultas', 'calendar-days', 'Minhas consultas'),
         ('exame', 'file-text', 'Resultados de exames'), ('pagamento', 'wallet', 'Pagamentos')]


def cabecalho_ajustada(pagina):
    atual = {p: (' aria-current="page"' if p == pagina else '') for p, _, _ in NAV_A}
    itens = '\n'.join(
        f'<li><a href="{p}.html"{atual[p]}>{icone(ic)}<span>{nome}</span></a></li>'
        for p, ic, nome in NAV_A)
    entrar_atual = ' aria-current="page"' if pagina == 'entrar' else ''
    return f'''<a class="pular" href="#conteudo">Pular para o conteúdo</a>
<header class="cab-a">
<div class="container topo">
<a class="marca" href="index.html">{MARCA}<span class="marca-texto"><b>Clínica Exemplo</b><small>Saúde integrada</small></span></a>
<div class="topo-acoes">
<a class="ajuda" href="atendimento.html">{icone('message-square-text')}<span class="longo">Ajuda: falar com uma pessoa por escrito</span><span class="curto">Falar com uma pessoa</span></a>
<a class="btn btn-contorno" href="entrar.html"{entrar_atual}>{icone('log-in')}<span>Entrar</span></a>
</div>
</div>
<nav class="menu-a" aria-label="Menu principal">
<div class="container">
<ul>
{itens}
</ul>
</div>
</nav>
</header>'''


RODAPE_A = f'''<footer class="rodape-a">
<div class="container colunas">
<div>
<a class="marca" href="index.html">{MARCA}<span class="marca-texto"><b>Clínica Exemplo</b><small>Saúde integrada</small></span></a>
<p style="margin-top:12px">Empresa fictícia, criada para a demonstração do projeto CLARO.</p>
</div>
<div>
<h2>Precisa de ajuda?</h2>
<p><a href="atendimento.html">Fale com uma pessoa por escrito</a>. Respondemos em até 1 hora.</p>
<p>Telefone: 0800 000 0000, de segunda a sexta, das 8h às 18h.</p>
</div>
<div>
<h2>Unidades</h2>
<ul><li>Centro: Rua A, 100</li><li>Aldeota: Avenida B, 250</li><li>Messejana: Rua C, 30</li></ul>
</div>
</div>
</footer>'''


def montar(versao, pagina):
    fonte = (RAIZ / versao / f'{pagina}.html').read_text()
    titulo = re.match(r'<!--\s*titulo:\s*(.*?)\s*-->', fonte).group(1)
    corpo = fonte.split('\n', 1)[1]
    corpo = corpo.replace('<!--@cabecalho-->', cabecalho_original(pagina) if versao == 'original' else cabecalho_ajustada(pagina))
    corpo = corpo.replace('<!--@rodape-->', RODAPE_O if versao == 'original' else RODAPE_A)
    corpo = corpo.replace('{{marca}}', MARCA)
    corpo = re.sub(r'\{\{ilustra:(\d)\}\}', lambda m: ilustracao(int(m.group(1))), corpo)
    corpo = re.sub(r'\{\{i:([a-z0-9-]+)\}\}', lambda m: icone(m.group(1)), corpo)
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="Demonstração do projeto CLARO: portal fictício da Clínica Exemplo, versão {versao}.">
<link rel="icon" href="../assets/marca.svg" type="image/svg+xml">
<link rel="preload" href="../assets/fontes/figtree-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../assets/fontes/fraunces-600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../assets/base.css">
<link rel="stylesheet" href="{versao}.css">
</head>
<body class="v-{versao}">
{faixa(versao, pagina)}
{corpo.strip()}
</body>
</html>
'''


def main():
    (DESTINO / 'assets' / 'marca.svg').write_text(MARCA.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ') + '\n')
    for versao in ('original', 'ajustada'):
        for pagina in PAGINAS:
            (DESTINO / versao / f'{pagina}.html').write_text(montar(versao, pagina))
    print('Páginas geradas em', DESTINO)


if __name__ == '__main__':
    main()
