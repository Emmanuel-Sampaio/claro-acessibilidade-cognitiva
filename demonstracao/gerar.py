#!/usr/bin/env python3
"""Monta o portal de demonstração do CLARO (Clínica Exemplo) a partir desta pasta.

Uso:
    python3 demonstracao/gerar.py                 # gera em documentacao/demo/
    python3 demonstracao/gerar.py pasta/de/saida  # gera em outra pasta

O que ele faz, para cada versão (original e ajustada):
  1. lê cada página de  <versao>/paginas/<pagina>.html  (só o miolo da página);
  2. troca os marcadores pelos pedaços repetidos que estão em  modelos/ :
       <!--@cabecalho-->   cabeçalho da versão
       <!--@rodape-->      rodapé da versão
       {{marca}}           símbolo da clínica
       {{ilustra:N}}       ilustração decorativa (N = 1, 2 ou 3)
       {{i:nome}}          ícone da biblioteca Lucide (modelos/icones/nome.svg)
  3. encaixa o resultado no esqueleto  modelos/documento.html ;
  4. liga os scripts: na ajustada, js/comum.js primeiro; depois js/<pagina>.js, se existir;
  5. copia estilos, scripts, fontes e imagens para a pasta de saída.

A pasta gerada não fica no repositório: o GitHub Actions roda este script antes de publicar o site.
"""
import pathlib
import re
import shutil
import sys

AQUI = pathlib.Path(__file__).resolve().parent
SAIDA = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else AQUI.parent / 'documentacao' / 'demo'
MODELOS = AQUI / 'modelos'
VERSOES = ('original', 'ajustada')
PAGINAS = ('index', 'entrar', 'agendar', 'consultas', 'exame', 'pagamento', 'atendimento')

# Menu da versão original: só ícones, com nomes internos que a pessoa não conhece (C3, C4)
MENU_ORIGINAL = {
    'index': ('house', 'Início'),
    'agendar': ('calendar-plus', 'Agendamento eletivo'),
    'consultas': ('clipboard-list', 'Gestão de agendamentos'),
    'exame': ('flask-conical', 'Hub de laudos'),
    'pagamento': ('wallet', 'Wallet'),
    'atendimento': ('headset', 'Care Center'),
}
# A ordem do menu muda em algumas páginas (barreira O5): 4 ordens diferentes nas 7 páginas
ORDEM_DO_MENU_ORIGINAL = {
    'exame': ['exame', 'index', 'pagamento', 'agendar', 'consultas', 'atendimento'],
    'atendimento': ['atendimento', 'index', 'exame', 'agendar'],
    'entrar': ['index', 'agendar', 'exame', 'pagamento', 'atendimento'],
}
ORDEM_PADRAO = ['index', 'agendar', 'consultas', 'exame', 'pagamento', 'atendimento']

# Menu da versão ajustada: ícone + nome da tarefa, sempre na mesma ordem (O5)
MENU_AJUSTADA = [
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

def modelo(nome):
    """Lê um arquivo de modelos/, sem o comentário explicativo da primeira linha."""
    texto = (MODELOS / nome).read_text(encoding='utf-8')
    return re.sub(r'^<!--.*?-->\n', '', texto, count=1, flags=re.S)


def preencher(texto, **valores):
    for chave, valor in valores.items():
        texto = texto.replace('{{' + chave + '}}', valor)
    return texto


def icone(nome):
    svg = (MODELOS / 'icones' / f'{nome}.svg').read_text(encoding='utf-8')
    desenho = re.sub(r'\s+', ' ', re.search(r'<svg[^>]*>(.*)</svg>', svg, re.S).group(1)).strip()
    return ('<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{desenho}</svg>')


def marca():
    svg = (AQUI / 'compartilhado' / 'marca.svg').read_text(encoding='utf-8').strip()
    return svg.replace(' xmlns="http://www.w3.org/2000/svg"', '')


def ilustracao(n):
    fundo, acento, extra = ILUSTRACOES[n]
    return preencher(modelo('ilustracao.svg').strip(), n=str(n), fundo=fundo, acento=acento, extra=extra)


def faixa(versao, pagina):
    outra = 'ajustada' if versao == 'original' else 'original'
    selo = ('<span class="selo selo-original">Versão original: com barreiras</span>' if versao == 'original'
            else '<span class="selo selo-ajustada">Versão ajustada pelo CLARO</span>')
    return preencher(modelo('faixa-demonstracao.html').strip(), selo=selo, outra=outra, pagina=pagina)


def cabecalho(versao, pagina):
    if versao == 'original':
        ordem = ORDEM_DO_MENU_ORIGINAL.get(pagina, ORDEM_PADRAO)
        itens = []
        for destino in ordem:
            nome_do_icone, nome = MENU_ORIGINAL[destino]
            ativo = ' class="ativo"' if destino == pagina else ''
            itens.append(f'<a href="{destino}.html" aria-label="{nome}" title="{nome}"{ativo}>{{{{i:{nome_do_icone}}}}}</a>')
        return preencher(modelo('cabecalho-original.html'), menu='\n'.join(itens))
    itens = []
    for destino, nome_do_icone, nome in MENU_AJUSTADA:
        atual = ' aria-current="page"' if destino == pagina else ''
        itens.append(f'<li><a href="{destino}.html"{atual}>{{{{i:{nome_do_icone}}}}}<span>{nome}</span></a></li>')
    entrar_atual = ' aria-current="page"' if pagina == 'entrar' else ''
    return preencher(modelo('cabecalho-ajustada.html'), menu='\n'.join(itens), entrar_atual=entrar_atual)


def scripts(versao, pagina):
    arquivos = ['comum.js'] if versao == 'ajustada' else []
    if (AQUI / versao / 'js' / f'{pagina}.js').exists():
        arquivos.append(f'{pagina}.js')
    return '\n'.join(f'<script src="js/{nome}"></script>' for nome in arquivos)


# ---------------------------------------------------------------- montagem

def montar_pagina(versao, pagina):
    fonte = (AQUI / versao / 'paginas' / f'{pagina}.html').read_text(encoding='utf-8')
    titulo = re.match(r'<!--\s*titulo:\s*(.*?)\s*-->', fonte).group(1)
    corpo = fonte.split('\n', 1)[1]
    corpo = corpo.replace('<!--@cabecalho-->', cabecalho(versao, pagina).strip())
    corpo = corpo.replace('<!--@rodape-->', modelo(f'rodape-{versao}.html').strip())
    corpo = corpo.replace('{{marca}}', marca())
    corpo = re.sub(r'\{\{ilustra:(\d)\}\}', lambda m: ilustracao(int(m.group(1))), corpo)
    corpo = re.sub(r'\{\{i:([a-z0-9-]+)\}\}', lambda m: icone(m.group(1)), corpo)
    return preencher(modelo('documento.html'), titulo=titulo, versao=versao, faixa=faixa(versao, pagina),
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
    # Página que apresenta a demonstração e arquivos comuns às duas versões
    copiar(AQUI / 'apresentacao' / 'index.html', SAIDA / 'index.html')
    copiar(AQUI / 'apresentacao' / 'estilo.css', SAIDA / 'apresentacao.css')
    for item in ('base.css', 'marca.svg', 'fontes', 'capturas'):
        copiar(AQUI / 'compartilhado' / item, SAIDA / 'compartilhado' / item)
    # As duas versões
    for versao in VERSOES:
        copiar(AQUI / versao / 'estilo.css', SAIDA / versao / 'estilo.css')
        copiar(AQUI / versao / 'js', SAIDA / versao / 'js')
        for pagina in PAGINAS:
            (SAIDA / versao / f'{pagina}.html').write_text(montar_pagina(versao, pagina), encoding='utf-8')
    print(f'Demonstração gerada em {SAIDA}')


if __name__ == '__main__':
    main()
