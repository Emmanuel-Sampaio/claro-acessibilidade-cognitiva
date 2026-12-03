#!/usr/bin/env python3
"""Monta o protótipo: o site fictício da Clínica Exemplo, nas versões Padrao e Adaptada.

Uso, na raiz do repositório:
    python3 Prototipo/montar.py                # monta em CLARO/Prototipo/ (entra no site)
    python3 Prototipo/montar.py outra/pasta    # monta em outra pasta

As duas versões fazem as mesmas 7 tarefas, com a mesma marca e o mesmo visual:
    Padrao/     como muitos sites são feitos hoje: com barreiras cognitivas, de propósito
    Adaptada/   as mesmas tarefas, adaptadas com o CLARO

Cada versão tem:
    Paginas/<pagina>.html   o conteúdo da página (sem cabeçalho nem rodapé)
    Scripts/<pagina>.js     o que a página faz (mesmo nome da página)
    Estilos/estilo.css      o visual próprio da versão

O script junta cada página com os componentes repetidos (Componentes/), liga os scripts
(na Adaptada, Scripts/comum.js vem antes) e copia estilos, fontes e imagens.
Marcadores usados nas páginas:
    <!--@cabecalho-->  <!--@rodape-->  {{marca}}  {{ilustra:N}}  {{i:nome-do-icone}}

A pasta montada não fica no repositório: o GitHub Actions roda este script antes de publicar o site.
"""
import pathlib
import re
import shutil
import sys

AQUI = pathlib.Path(__file__).resolve().parent
SAIDA = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else AQUI.parent / 'CLARO' / 'Prototipo'
COMPONENTES = AQUI / 'Componentes'
COMUM = AQUI / 'Comum'
VERSOES = ('Padrao', 'Adaptada')
PAGINAS = ('index', 'entrar', 'agendar', 'consultas', 'exame', 'pagamento', 'atendimento')

# Como cada versão aparece escrita nas páginas
SELO = {
    'Padrao': '<span class="selo selo-padrao">Versão padrão: com barreiras</span>',
    'Adaptada': '<span class="selo selo-adaptada">Versão adaptada com o CLARO</span>',
}
NOME = {'Padrao': 'padrão', 'Adaptada': 'adaptada'}
CLASSE = {'Padrao': 'v-padrao', 'Adaptada': 'v-adaptada'}

# Menu da versão padrão: só ícones, com nomes internos que a pessoa não conhece (C3, C4)
MENU_PADRAO = {
    'index': ('house', 'Início'),
    'agendar': ('calendar-plus', 'Agendamento eletivo'),
    'consultas': ('clipboard-list', 'Gestão de agendamentos'),
    'exame': ('flask-conical', 'Hub de laudos'),
    'pagamento': ('wallet', 'Wallet'),
    'atendimento': ('headset', 'Care Center'),
}
# Na versão padrão, a ordem do menu muda em algumas páginas (barreira O5): 4 ordens nas 7 páginas
ORDEM_DO_MENU_PADRAO = {
    'exame': ['exame', 'index', 'pagamento', 'agendar', 'consultas', 'atendimento'],
    'atendimento': ['atendimento', 'index', 'exame', 'agendar'],
    'entrar': ['index', 'agendar', 'exame', 'pagamento', 'atendimento'],
}
ORDEM_HABITUAL = ['index', 'agendar', 'consultas', 'exame', 'pagamento', 'atendimento']

# Menu da versão adaptada: ícone + nome da tarefa, sempre na mesma ordem (O5)
MENU_ADAPTADA = [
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


# ---------------------------------------------------------------- componentes

def componente(caminho):
    """Lê um arquivo de Componentes/, sem o comentário explicativo da primeira linha."""
    texto = (COMPONENTES / caminho).read_text(encoding='utf-8')
    return re.sub(r'^<!--.*?-->\n', '', texto, count=1, flags=re.S)


def preencher(texto, **valores):
    for chave, valor in valores.items():
        texto = texto.replace('{{' + chave + '}}', valor)
    return texto


def icone(nome):
    svg = (COMPONENTES / 'Icones' / f'{nome}.svg').read_text(encoding='utf-8')
    desenho = re.sub(r'\s+', ' ', re.search(r'<svg[^>]*>(.*)</svg>', svg, re.S).group(1)).strip()
    return ('<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{desenho}</svg>')


def marca():
    return (COMUM / 'marca.svg').read_text(encoding='utf-8').strip().replace(' xmlns="http://www.w3.org/2000/svg"', '')


def ilustracao(n):
    fundo, acento, extra = ILUSTRACOES[n]
    return preencher(componente('ilustracao.svg').strip(), n=str(n), fundo=fundo, acento=acento, extra=extra)


def faixa(versao, pagina):
    outra = 'Adaptada' if versao == 'Padrao' else 'Padrao'
    return preencher(componente('faixa.html').strip(), selo=SELO[versao], pasta_da_outra=outra,
                     nome_da_outra=NOME[outra], pagina=pagina)


def cabecalho(versao, pagina):
    if versao == 'Padrao':
        itens = []
        for destino in ORDEM_DO_MENU_PADRAO.get(pagina, ORDEM_HABITUAL):
            nome_do_icone, nome = MENU_PADRAO[destino]
            ativo = ' class="ativo"' if destino == pagina else ''
            itens.append(f'<a href="{destino}.html" aria-label="{nome}" title="{nome}"{ativo}>{{{{i:{nome_do_icone}}}}}</a>')
        return preencher(componente('Padrao/cabecalho.html'), menu='\n'.join(itens))
    itens = []
    for destino, nome_do_icone, nome in MENU_ADAPTADA:
        atual = ' aria-current="page"' if destino == pagina else ''
        itens.append(f'<li><a href="{destino}.html"{atual}>{{{{i:{nome_do_icone}}}}}<span>{nome}</span></a></li>')
    entrar_atual = ' aria-current="page"' if pagina == 'entrar' else ''
    return preencher(componente('Adaptada/cabecalho.html'), menu='\n'.join(itens), entrar_atual=entrar_atual)


def scripts(versao, pagina):
    arquivos = ['comum.js'] if versao == 'Adaptada' else []
    if (AQUI / versao / 'Scripts' / f'{pagina}.js').exists():
        arquivos.append(f'{pagina}.js')
    return '\n'.join(f'<script src="Scripts/{nome}"></script>' for nome in arquivos)


# ---------------------------------------------------------------- montagem

def montar_pagina(versao, pagina):
    fonte = (AQUI / versao / 'Paginas' / f'{pagina}.html').read_text(encoding='utf-8')
    titulo = re.match(r'<!--\s*titulo:\s*(.*?)\s*-->', fonte).group(1)
    corpo = fonte.split('\n', 1)[1]
    corpo = corpo.replace('<!--@cabecalho-->', cabecalho(versao, pagina).strip())
    corpo = corpo.replace('<!--@rodape-->', componente(f'{versao}/rodape.html').strip())
    corpo = corpo.replace('{{marca}}', marca())
    corpo = re.sub(r'\{\{ilustra:(\d)\}\}', lambda m: ilustracao(int(m.group(1))), corpo)
    corpo = re.sub(r'\{\{i:([a-z0-9-]+)\}\}', lambda m: icone(m.group(1)), corpo)
    return preencher(componente('esqueleto.html'), titulo=titulo, nome_da_versao=NOME[versao], classe_da_versao=CLASSE[versao],
                     faixa=faixa(versao, pagina), corpo=corpo.strip(), scripts=scripts(versao, pagina))


def copiar(origem, destino):
    destino.parent.mkdir(parents=True, exist_ok=True)
    if origem.is_dir():
        shutil.copytree(origem, destino, dirs_exist_ok=True)
    else:
        shutil.copy2(origem, destino)


def main():
    if SAIDA.exists():
        shutil.rmtree(SAIDA)
    # Página de início do protótipo (apresenta as duas versões) e arquivos comuns às duas
    copiar(AQUI / 'Inicio' / 'index.html', SAIDA / 'index.html')
    copiar(AQUI / 'Inicio' / 'estilo.css', SAIDA / 'inicio.css')
    copiar(COMUM, SAIDA / 'Comum')
    # As duas versões
    for versao in VERSOES:
        copiar(AQUI / versao / 'Estilos', SAIDA / versao / 'Estilos')
        copiar(AQUI / versao / 'Scripts', SAIDA / versao / 'Scripts')
        for pagina in PAGINAS:
            (SAIDA / versao / f'{pagina}.html').write_text(montar_pagina(versao, pagina), encoding='utf-8')
    print(f'Protótipo montado em {SAIDA}')


if __name__ == '__main__':
    main()
