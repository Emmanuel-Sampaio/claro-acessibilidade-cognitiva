#!/usr/bin/env python3
"""Monta o portal de exemplo (Clínica Exemplo, fictícia) nas suas duas versões.

Uso, na raiz do repositório:
    python3 portal-de-exemplo/montar_portal.py                 # monta em site/portal-de-exemplo/
    python3 portal-de-exemplo/montar_portal.py outra/pasta      # monta em outra pasta

As duas versões fazem as mesmas 7 tarefas, com a mesma marca e o mesmo visual:
    versao-com-barreiras/   barreiras cognitivas comuns em serviços reais, de propósito
    versao-com-claro/       as mesmas tarefas, aplicando o CLARO

Cada versão tem:
    paginas/<pagina>.html   o conteúdo da página (sem cabeçalho nem rodapé)
    logica/<pagina>.js      o que a página faz (mesmo nome da página)
    estilo.css              o visual próprio da versão

O script junta cada página com as partes repetidas (partes-repetidas/), liga a lógica
(na versão com o CLARO, logica/comum.js vem antes) e copia estilos, fontes e imagens.
Marcadores usados nas páginas:
    <!--@cabecalho-->  <!--@rodape-->  {{marca}}  {{ilustra:N}}  {{i:nome-do-icone}}

A pasta montada não fica no repositório: o GitHub Actions roda este script antes de publicar o site.
"""
import pathlib
import re
import shutil
import sys

AQUI = pathlib.Path(__file__).resolve().parent
SAIDA = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else AQUI.parent / 'site' / 'portal-de-exemplo'
PARTES = AQUI / 'partes-repetidas'
COMUM = AQUI / 'comum-as-duas-versoes'
COM_BARREIRAS, COM_CLARO = 'versao-com-barreiras', 'versao-com-claro'
VERSOES = (COM_BARREIRAS, COM_CLARO)
# Como cada versão aparece escrita nas páginas
NOME_DA_VERSAO = {COM_BARREIRAS: 'com barreiras', COM_CLARO: 'com o CLARO'}
CLASSE_DA_VERSAO = {COM_BARREIRAS: 'v-com-barreiras', COM_CLARO: 'v-com-claro'}
PAGINAS = ('index', 'entrar', 'agendar', 'consultas', 'exame', 'pagamento', 'atendimento')

# Menu da versão com barreiras: só ícones, com nomes internos que a pessoa não conhece (C3, C4)
MENU_COM_BARREIRAS = {
    'index': ('house', 'Início'),
    'agendar': ('calendar-plus', 'Agendamento eletivo'),
    'consultas': ('clipboard-list', 'Gestão de agendamentos'),
    'exame': ('flask-conical', 'Hub de laudos'),
    'pagamento': ('wallet', 'Wallet'),
    'atendimento': ('headset', 'Care Center'),
}
# A ordem do menu muda em algumas páginas (barreira O5): 4 ordens diferentes nas 7 páginas
ORDEM_DO_MENU_COM_BARREIRAS = {
    'exame': ['exame', 'index', 'pagamento', 'agendar', 'consultas', 'atendimento'],
    'atendimento': ['atendimento', 'index', 'exame', 'agendar'],
    'entrar': ['index', 'agendar', 'exame', 'pagamento', 'atendimento'],
}
ORDEM_PADRAO = ['index', 'agendar', 'consultas', 'exame', 'pagamento', 'atendimento']

# Menu da versão com o CLARO: ícone + nome da tarefa, sempre na mesma ordem (O5)
MENU_COM_CLARO = [
    ('index', 'house', 'Início'),
    ('agendar', 'calendar-plus', 'Marcar consulta'),
    ('consultas', 'calendar-days', 'Minhas consultas'),
    ('exame', 'file-text', 'Resultados de exames'),
    ('pagamento', 'wallet', 'Pagamentos'),
]

# Variações da ilustração: cor do arco, cor de destaque e um elemento extra
ILUSTRACOES = {
    1: ('#cdebdd', '#f07a55', ''),
    2: ('#f8c9b6', '#14574b', '<g transform="translate(372 40)"><circle cx="62" cy="62" r="62" fill="#f07a55"/>'
                              '<text x="62" y="76" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="40" '
                              'font-weight="700" fill="#2b1209">−20%</text></g>'),
    3: ('#c9dcef', '#f07a55', '<g transform="translate(388 56)"><rect width="104" height="104" rx="28" fill="#0f3d35"/>'
                              '<path d="M52 30v36m0 0-14-14m14 14 14-14M34 76h36" stroke="#ffffff" stroke-width="7" '
                              'stroke-linecap="round" stroke-linejoin="round" fill="none"/></g>'),
}


# ---------------------------------------------------------------- pedaços

def parte(nome):
    """Lê um arquivo de partes-repetidas/, sem o comentário explicativo da primeira linha."""
    texto = (PARTES / nome).read_text(encoding='utf-8')
    return re.sub(r'^<!--.*?-->\n', '', texto, count=1, flags=re.S)


def preencher(texto, **valores):
    for chave, valor in valores.items():
        texto = texto.replace('{{' + chave + '}}', valor)
    return texto


def icone(nome):
    svg = (PARTES / 'icones' / f'{nome}.svg').read_text(encoding='utf-8')
    desenho = re.sub(r'\s+', ' ', re.search(r'<svg[^>]*>(.*)</svg>', svg, re.S).group(1)).strip()
    return ('<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{desenho}</svg>')


def marca():
    svg = (COMUM / 'marca.svg').read_text(encoding='utf-8').strip()
    return svg.replace(' xmlns="http://www.w3.org/2000/svg"', '')


def ilustracao(n):
    fundo, acento, extra = ILUSTRACOES[n]
    return preencher(parte('ilustracao.svg').strip(), n=str(n), fundo=fundo, acento=acento, extra=extra)


def faixa(versao, pagina):
    outra = COM_CLARO if versao == COM_BARREIRAS else COM_BARREIRAS
    selo = ('<span class="selo selo-com-barreiras">Versão com barreiras</span>' if versao == COM_BARREIRAS
            else '<span class="selo selo-com-claro">Versão com o CLARO</span>')
    return preencher(parte('faixa-do-topo.html').strip(), selo=selo, pasta_da_outra=outra,
                     nome_da_outra=NOME_DA_VERSAO[outra], pagina=pagina)


def cabecalho(versao, pagina):
    if versao == COM_BARREIRAS:
        ordem = ORDEM_DO_MENU_COM_BARREIRAS.get(pagina, ORDEM_PADRAO)
        itens = []
        for destino in ordem:
            nome_do_icone, nome = MENU_COM_BARREIRAS[destino]
            ativo = ' class="ativo"' if destino == pagina else ''
            itens.append(f'<a href="{destino}.html" aria-label="{nome}" title="{nome}"{ativo}>{{{{i:{nome_do_icone}}}}}</a>')
        return preencher(parte('cabecalho-com-barreiras.html'), menu='\n'.join(itens))
    itens = []
    for destino, nome_do_icone, nome in MENU_COM_CLARO:
        atual = ' aria-current="page"' if destino == pagina else ''
        itens.append(f'<li><a href="{destino}.html"{atual}>{{{{i:{nome_do_icone}}}}}<span>{nome}</span></a></li>')
    entrar_atual = ' aria-current="page"' if pagina == 'entrar' else ''
    return preencher(parte('cabecalho-com-claro.html'), menu='\n'.join(itens), entrar_atual=entrar_atual)


def scripts(versao, pagina):
    arquivos = ['comum.js'] if versao == COM_CLARO else []
    if (AQUI / versao / 'logica' / f'{pagina}.js').exists():
        arquivos.append(f'{pagina}.js')
    return '\n'.join(f'<script src="logica/{nome}"></script>' for nome in arquivos)


# ---------------------------------------------------------------- montagem

def montar_pagina(versao, pagina):
    fonte = (AQUI / versao / 'paginas' / f'{pagina}.html').read_text(encoding='utf-8')
    titulo = re.match(r'<!--\s*titulo:\s*(.*?)\s*-->', fonte).group(1)
    corpo = fonte.split('\n', 1)[1]
    corpo = corpo.replace('<!--@cabecalho-->', cabecalho(versao, pagina).strip())
    rodape = 'rodape-com-barreiras.html' if versao == COM_BARREIRAS else 'rodape-com-claro.html'
    corpo = corpo.replace('<!--@rodape-->', parte(rodape).strip())
    corpo = corpo.replace('{{marca}}', marca())
    corpo = re.sub(r'\{\{ilustra:(\d)\}\}', lambda m: ilustracao(int(m.group(1))), corpo)
    corpo = re.sub(r'\{\{i:([a-z0-9-]+)\}\}', lambda m: icone(m.group(1)), corpo)
    return preencher(parte('esqueleto-da-pagina.html'), titulo=titulo, nome_da_versao=NOME_DA_VERSAO[versao],
                     classe_da_versao=CLASSE_DA_VERSAO[versao], faixa=faixa(versao, pagina),
                     corpo=corpo.strip(), scripts=scripts(versao, pagina))


def copiar(origem, destino):
    destino.parent.mkdir(parents=True, exist_ok=True)
    if origem.is_dir():
        shutil.copytree(origem, destino, dirs_exist_ok=True)
    else:
        shutil.copy2(origem, destino)


def main():
    if SAIDA.exists():
        shutil.rmtree(SAIDA)
    # Página de entrada (apresenta as duas versões) e arquivos comuns às duas versões
    copiar(AQUI / 'pagina-de-entrada' / 'index.html', SAIDA / 'index.html')
    copiar(AQUI / 'pagina-de-entrada' / 'estilo.css', SAIDA / 'pagina-de-entrada.css')
    for item in ('base.css', 'marca.svg', 'fontes', 'capturas'):
        copiar(COMUM / item, SAIDA / 'comum-as-duas-versoes' / item)
    # As duas versões
    for versao in VERSOES:
        copiar(AQUI / versao / 'estilo.css', SAIDA / versao / 'estilo.css')
        copiar(AQUI / versao / 'logica', SAIDA / versao / 'logica')
        for pagina in PAGINAS:
            (SAIDA / versao / f'{pagina}.html').write_text(montar_pagina(versao, pagina), encoding='utf-8')
    print(f'Portal de exemplo montado em {SAIDA}')


if __name__ == '__main__':
    main()
