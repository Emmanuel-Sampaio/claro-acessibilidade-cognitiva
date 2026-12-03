"""Avaliação analítica do CLARO: mede as duas versões do portal fictício da Clínica Exemplo.

Uso (da raiz do repositório):
    pip install -r avaliacao/requirements.txt && python3 -m playwright install chromium
    npm install --prefix avaliacao            # axe-core, HTML_CodeSniffer e Lighthouse
    python3 portal-de-exemplo/montar_portal.py   # monta as páginas em site/portal-de-exemplo/
    python3 avaliacao/medir.py                # mede e grava avaliacao/resultados/medidas.json
    python3 avaliacao/resumir.py              # gera as tabelas a partir das medidas

O script sobe sozinho um servidor local para as páginas. Sem o Lighthouse instalado,
as notas dele ficam de fora e o resto da medição continua.

Duas partes:
1. Dados de acessibilidade por página: axe-core, HTML_CodeSniffer e Lighthouse (WCAG A/AA),
   mais medidas simples (palavras, menor fonte, controles só com ícone, mudanças sem ação).
2. Os 34 testes por tarefa: cada um faz a tarefa como uma pessoa faria e registra o que aconteceu.
   O relógio do navegador é controlado (page.clock) para simular esperas de minutos.
"""
import argparse, asyncio, functools, http.server, json, os, pathlib, re, shutil, subprocess, tempfile, threading
from playwright.async_api import async_playwright

AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = AQUI.parent
MODULOS = AQUI / 'node_modules'

parametros = argparse.ArgumentParser(description='Mede as duas versões do portal de exemplo.')
parametros.add_argument('--pasta', default=RAIZ / 'site', type=pathlib.Path,
                        help='pasta servida, que contém portal-de-exemplo/; padrão: site/')
parametros.add_argument('--saida', default=AQUI / 'resultados' / 'medidas.json', type=pathlib.Path)
parametros.add_argument('--porta', default=8799, type=int)
ARGS = parametros.parse_args()

BASE = f'http://localhost:{ARGS.porta}'
SAIDA = ARGS.saida
AXE_JS = (MODULOS / 'axe-core' / 'axe.min.js').read_text()
HTMLCS_JS = (MODULOS / 'html_codesniffer' / 'build' / 'HTMLCS.js').read_text()
LIGHTHOUSE = shutil.which('lighthouse', path=str(MODULOS / '.bin'))
COM_BARREIRAS, COM_CLARO = 'versao-com-barreiras', 'versao-com-claro'  # pastas das duas versões
PAGINAS = ['index', 'entrar', 'agendar', 'consultas', 'exame', 'pagamento', 'atendimento']
VOGAIS = re.compile(r'[aeiouáéíóúâêôãõàüy]+', re.I)
SIGLAS = ['GJ', 'HbA1c', 'CT', 'LDL', 'HDL', 'TG', 'TSH', 'VR', 'CLG', 'CTR', 'CARD', 'ALD', 'DERM', 'MSJ', 'AG', 'CNS', 'CET']


def flesch_pt(texto):
    """Índice de Flesch adaptado ao português (Martins et al., 1996); sílabas aproximadas por grupos de vogais."""
    frases = [f for f in re.split(r'[.!?:;]+', texto) if f.strip()]
    palavras = re.findall(r"[A-Za-zÀ-ÿ]+", texto)
    if not frases or not palavras:
        return None
    silabas = sum(max(1, len(VOGAIS.findall(p))) for p in palavras)
    asl, asw = len(palavras) / len(frases), silabas / len(palavras)
    return {'indice': round(248.835 - 1.015 * asl - 84.6 * asw, 1), 'palavras_por_frase': round(asl, 1)}


def url(v, p):
    return f'{BASE}/portal-de-exemplo/{v}/{p}.html'


async def nova(b, v, p, relogio=False, limpar=True, largura=1280):
    pg = await b.new_page(viewport={'width': largura, 'height': 900})
    if relogio:
        await pg.clock.install()
    await pg.goto(url(v, p))
    if limpar:
        await pg.evaluate('localStorage.clear()')
    return pg


async def axe(pg):
    await pg.add_script_tag(content=AXE_JS)
    return await pg.evaluate("""axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']})
      .then(r=>r.violations.map(v=>({id:v.id, impacto:v.impact, ocorrencias:v.nodes.length,
        wcag:v.tags.filter(t=>/^wcag\\d{3,4}$/.test(t))})))""")


async def htmlcs(pg):
    """HTML_CodeSniffer (Squiz), padrão WCAG2AA: erros (tipo 1) e avisos (tipo 2)."""
    await pg.add_script_tag(content=HTMLCS_JS)
    return await pg.evaluate("""() => new Promise(ok => HTMLCS.process('WCAG2AA', document, () => {
        const m = HTMLCS.getMessages().filter(x => !(x.element && x.element.closest && x.element.closest('.faixa-topo')));
        const erros = m.filter(x => x.type === 1), avisos = m.filter(x => x.type === 2);
        const porRegra = {}; erros.forEach(x => { const c = x.code.split('.').slice(3, 5).join('.'); porRegra[c] = (porRegra[c] || 0) + 1; });
        ok({erros: erros.length, avisos: avisos.length, regras_erro: porRegra});
      }))""")


def lighthouse(endereco):
    if not LIGHTHOUSE:
        return None
    with tempfile.NamedTemporaryFile(suffix='.json', delete=False) as f:
        saida = f.name
    subprocess.run([LIGHTHOUSE, endereco, '--only-categories=accessibility', '--output=json', f'--output-path={saida}', '--quiet',
                    '--chrome-flags=--headless=new --no-sandbox'], check=True, timeout=180)
    d = json.load(open(saida)); os.unlink(saida)
    reprovadas = sorted(k for k, a in d['audits'].items() if a.get('score') == 0 and a.get('scoreDisplayMode') == 'binary')
    return {'nota': round(d['categories']['accessibility']['score'] * 100), 'auditorias_reprovadas': reprovadas}


async def mudancas_sem_acao(pg, ms=7000):
    await pg.evaluate("""() => { window.__m = 0; new MutationObserver(ms => { window.__m += ms.length; })
      .observe(document.body,{subtree:true,childList:true,characterData:true,attributes:true,attributeFilter:['style','hidden','class']}); }""")
    await pg.clock.run_for(ms)
    return await pg.evaluate('window.__m')


async def texto_visivel(pg, seletor='main'):
    # Intl.NumberFormat usa espaço não separável depois de "R$": normaliza para comparar
    return (await pg.evaluate(f"document.querySelector('{seletor}').innerText")).replace(' ', ' ')


async def textos(pg, seletor):
    """Junta o texto de vários elementos (parágrafos, itens de lista) para medir a legibilidade."""
    return ' '.join(await pg.evaluate(f"[...document.querySelectorAll('{seletor}')].map(e => e.innerText.trim())"))


# checkVisibility conta também elementos fixos na tela (bolha de chat, avisos) e ignora slides escondidos do carrossel
SO_ICONE = """[...document.querySelectorAll('a, button')].filter(e => e.checkVisibility({checkOpacity: true, checkVisibilityCSS: true}) && !e.closest('.faixa-topo')
    && !/[A-Za-zÀ-ÿ]/.test(e.innerText)).length"""
MENOR_FONTE = """Math.min(...[...document.querySelectorAll('body *')].filter(e => !e.closest('.faixa-topo, .marca, .sr') && e.checkVisibility({checkOpacity: true, checkVisibilityCSS: true})
    && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())).map(e => parseFloat(getComputedStyle(e).fontSize)))"""


async def dados_da_pagina(b, v, p):
    """Dados de acessibilidade de uma página: ferramentas automáticas e medidas simples."""
    pg = await nova(b, v, p, relogio=True)
    r = {'mudancas_sem_acao_7s': await mudancas_sem_acao(pg)}
    await pg.close()
    pg = await nova(b, v, p)
    r['axe'] = await axe(pg)
    r['axe_ocorrencias'] = sum(x['ocorrencias'] for x in r['axe'])
    r['htmlcs'] = await htmlcs(pg)
    r['palavras'] = len(re.findall(r"[A-Za-zÀ-ÿ0-9]+", await texto_visivel(pg)))
    r['menor_fonte_px'] = await pg.evaluate(MENOR_FONTE)
    r['controles_so_com_icone'] = await pg.evaluate(SO_ICONE)
    r['menu'] = await pg.evaluate("[...document.querySelectorAll('header nav a')].map(a=>(a.getAttribute('aria-label')||a.innerText).trim()).join(' | ')")
    await pg.close()
    r['lighthouse'] = lighthouse(url(v, p))
    return r


async def geral(paginas):
    r = {'ordens_de_menu_diferentes': len({d['menu'] for d in paginas.values()}),
         'violacoes_axe_total': sum(d['axe_ocorrencias'] for d in paginas.values()),
         'regras_axe': sorted({x['id'] for d in paginas.values() for x in d['axe']}),
         'erros_htmlcs_total': sum(d['htmlcs']['erros'] for d in paginas.values())}
    if all(d['lighthouse'] for d in paginas.values()):
        notas = [d['lighthouse']['nota'] for d in paginas.values()]
        r['lighthouse_media'] = round(sum(notas) / len(notas), 1)
        r['lighthouse_min'] = min(notas)
    return r


async def inicio(b, v):
    r = {}
    pg = await nova(b, v, 'index', relogio=True)
    r['inicio_mudancas_sem_acao_7s'] = await mudancas_sem_acao(pg)
    r['inicio_popup_abriu_sozinho'] = await pg.evaluate("!!document.getElementById('popup') && getComputedStyle(document.getElementById('popup')).display !== 'none'")
    r['inicio_links_so_com_icone'] = await pg.evaluate(SO_ICONE.replace("'a, button'", "'a'"))
    r['inicio_animacao_continua'] = await pg.evaluate("[...document.querySelectorAll('*')].some(e => getComputedStyle(e).animationIterationCount === 'infinite')")
    return r


# Lê os caracteres da imagem do CAPTCHA, como faria uma pessoa que enxerga (a imagem muda a cada tentativa errada)
LER_CAPTCHA = "[...document.querySelectorAll('#captcha-img text')].map(t => t.textContent).join('')"


async def entrar(b, v):
    r = {}
    pg = await nova(b, v, 'entrar', relogio=True)
    r['captcha_exigido'] = await pg.locator('#captcha').count() > 0
    r['colar_senha_bloqueado'] = not await pg.evaluate("document.getElementById('senha').dispatchEvent(new ClipboardEvent('paste',{cancelable:true,bubbles:true}))")
    r['indica_o_passo'] = bool(re.search(r'passo 1 de 2', await texto_visivel(pg), re.I))
    # CPF sem pontos
    await pg.fill('#cpf', '12345678909'); await pg.fill('#senha', 'segredo')
    if r['captcha_exigido']:
        await pg.fill('#captcha', await pg.evaluate(LER_CAPTCHA))
    await pg.click('#passo1 button[type=submit]')
    r['cpf_sem_pontos_aceito'] = await pg.is_visible('#passo2')
    if not r['cpf_sem_pontos_aceito']:
        r['mensagem_de_erro_login'] = await texto_visivel(pg, '#erro1')
        await pg.fill('#cpf', '123.456.789-09'); await pg.fill('#senha', 'segredo'); await pg.fill('#captcha', await pg.evaluate(LER_CAPTCHA))
        await pg.click('#passo1 button[type=submit]')
    r['colar_codigo_bloqueado'] = not await pg.evaluate("document.getElementById('codigo').dispatchEvent(new ClipboardEvent('paste',{cancelable:true,bubbles:true}))")
    await pg.fill('#codigo', '482913')
    await pg.clock.run_for(70_000)
    r['codigo_mantido_apos_70s'] = await pg.input_value('#codigo') == '482913'
    await pg.click('#passo2 button[type=submit]')
    await pg.wait_for_timeout(300)
    r['entrou_depois_de_esperar_70s'] = pg.url.endswith('index.html')
    return r


async def agendar(b, v):
    r = {}
    if v == COM_BARREIRAS:
        pg = await nova(b, v, 'agendar', relogio=True)
        r['campos_por_tela_max'] = await pg.evaluate("[...document.querySelectorAll('main input,main select,main textarea')].filter(e=>e.offsetParent).length")
        r['legibilidade'] = flesch_pt(await textos(pg, '#intro'))
        for i, val in [('nome', 'Ana Souza'), ('cpf', '123.456.789-09'), ('tel', '85912345678')]:
            await pg.fill('#' + i, val)
        await pg.clock.run_for(185_000)
        r['campos_mantidos_apos_3min'] = await pg.evaluate("['nome','cpf','tel'].filter(i=>document.getElementById(i).value).length")
        pg2 = await nova(b, v, 'agendar')
        for i, val in [('nome', 'Ana Souza'), ('cpf', '123.456.789-09'), ('tel', '85912345678')]:
            await pg2.fill('#' + i, val)
        await pg2.reload()
        r['campos_mantidos_apos_recarregar'] = await pg2.evaluate("['nome','cpf','tel'].filter(i=>document.getElementById(i).value).length")
        await pg2.click('#form button[type=submit]')
        r['campos_com_erro'] = await pg2.evaluate("document.querySelectorAll('.invalido').length")
        r['campos_com_erro_explicado'] = 0
        r['mensagem_de_erro'] = await texto_visivel(pg2, '#erro-geral')
        pg3 = await nova(b, v, 'agendar', relogio=True)
        dados = {'nome': 'Ana Souza', 'cpf': '123.456.789-09', 'nasc': '10/03/1990', 'tel': '85912345678', 'email': 'ana@email.com', 'email2': 'ana@email.com',
                 'data': '10/12/2026', 'cart': '123456', 'cep': '60000000', 'end': 'Rua B, 20', 'cid': 'Fortaleza', 'captcha': '12'}
        for k, val in dados.items():
            await pg3.fill('#' + k, val)
        for k, val in [('esp', 'Clínica geral'), ('unidade', 'Centro'), ('hora', '08:00'), ('conv', 'Básico')]:
            await pg3.select_option('#' + k, val)
        await pg3.click('#form button[type=submit]')
        r['dados_pedidos'] = len(dados) + 4
        r['concluiu'] = 'Protocolo' in await texto_visivel(pg3, '#sucesso')
        await pg3.clock.run_for(4000)
        r['confirmacao_visivel_apos_4s'] = 'Protocolo' in await texto_visivel(pg3, '#sucesso')
        r['valor_em_reais'] = bool(re.search(r'R\$\s?\d', await texto_visivel(pg3)))
        return r
    pg = await nova(b, v, 'agendar', relogio=True)
    r['legibilidade'] = flesch_pt(await textos(pg, '#inicio p, #inicio li'))
    await pg.click('#comecar')
    maximo, n = 0, 0
    for etapa in (1, 2, 3, 4):
        maximo = max(maximo, await pg.evaluate("""[...document.querySelectorAll('main input,main select,main textarea')].filter(e=>e.offsetParent)
            .map(e=>e.type==='radio'?'r:'+e.name:e.id).filter((x,i,a)=>a.indexOf(x)===i).length"""))
        if etapa == 1:
            await pg.click('#avancar')
            r['campos_com_erro'] = await pg.evaluate("document.querySelectorAll('[aria-invalid=true]').length")
            r['campos_com_erro_explicado'] = await pg.evaluate("[...document.querySelectorAll('[aria-invalid=true]')].filter(c => (c.getAttribute('aria-describedby')||'').split(' ').some(id => (document.getElementById(id)||{}).textContent)).length")
            await pg.fill('#cpf', '123456789'); await pg.click('#avancar')
            r['mensagem_de_erro'] = await texto_visivel(pg, '#cpf-erro')
            for s, val in [('#nome', 'Ana Souza'), ('#cpf', '12345678909'), ('#nasc', '1990-03-10'), ('#cel', '85 91234-5678')]:
                await pg.fill(s, val); n += 1
        if etapa == 2:
            await pg.check('input[name=esp][value="Clínica geral"]'); await pg.check('input[name=dia] >> nth=0'); n += 2
        if etapa == 3:
            await pg.check('input[name=pag][value=basico]'); n += 1
        if etapa == 4:
            r['valor_em_reais'] = bool(re.search(r'R\$\s?\d', await texto_visivel(pg, '#total')))
        await pg.click('#avancar')
    r['campos_por_tela_max'], r['dados_pedidos'] = maximo, n
    r['concluiu'] = await pg.is_visible('#fim')
    await pg.clock.run_for(4000)
    r['confirmacao_visivel_apos_4s'] = await pg.is_visible('#fim')
    pg2 = await nova(b, v, 'agendar', relogio=True)
    await pg2.click('#comecar')
    for s, val in [('#nome', 'Ana Souza'), ('#cpf', '12345678909'), ('#nasc', '1990-03-10')]:
        await pg2.fill(s, val)
    await pg2.clock.run_for(185_000)
    r['campos_mantidos_apos_3min'] = await pg2.evaluate("['nome','cpf','nasc'].filter(i=>document.getElementById(i).value).length")
    await pg2.reload(); await pg2.click('#comecar')
    r['campos_mantidos_apos_recarregar'] = await pg2.evaluate("['nome','cpf','nasc'].filter(i=>document.getElementById(i).value).length")
    return r


async def consultas(b, v):
    r = {}
    pg = await nova(b, v, 'consultas', relogio=True)
    texto = await texto_visivel(pg)
    r['siglas_sem_explicacao'] = sorted({s for s in SIGLAS if re.search(r'\b' + re.escape(s) + r'\b', texto)} -
                                        set(await pg.evaluate("[...document.querySelectorAll('abbr[title]')].map(a=>a.textContent)")))
    contar = "document.querySelectorAll('#lista [data-consulta]').length"
    antes = await pg.evaluate(contar)
    await pg.click('.lixeira >> nth=0' if v == COM_BARREIRAS else '[data-cancelar] >> nth=0')
    depois = await pg.evaluate(contar)
    r['pede_confirmacao_antes'] = depois == antes
    if r['pede_confirmacao_antes']:
        r['diz_consequencias'] = 'custo' in (await texto_visivel(pg)).lower()
        await pg.click('[data-sim]')
    r['cancelou'] = await pg.evaluate(contar) == antes - 1
    await pg.clock.run_for(4000)
    r['aviso_visivel_apos_4s'] = await pg.evaluate("[...document.querySelectorAll('#toast, #status')].some(e => e.offsetParent && e.textContent.trim())")
    desfazer = pg.get_by_role('button', name=re.compile('Desfazer'))
    r['pode_desfazer'] = await desfazer.count() > 0
    if r['pode_desfazer']:
        await desfazer.click()
        r['desfazer_restaurou'] = await pg.evaluate(contar) == antes
    return r


async def exame(b, v):
    r = {}
    pg = await nova(b, v, 'exame')
    texto = await texto_visivel(pg)
    r['tem_resumo'] = await pg.locator('#resumo').count() > 0
    r['legibilidade_primeiro_texto'] = flesch_pt(await textos(pg, '#resumo p' if r['tem_resumo'] else '#texto-laudo'))
    r['situacao_em_texto'] = await pg.evaluate("[...document.querySelectorAll('tbody tr')].filter(tr => /esperado|acima|abaixo|normal|alterado/i.test(tr.lastElementChild.textContent)).length")
    r['linhas'] = await pg.evaluate("document.querySelectorAll('tbody tr').length")
    explicadas = set(await pg.evaluate("[...document.querySelectorAll('abbr[title]')].map(a=>a.textContent)"))
    presentes = {s for s in SIGLAS if re.search(r'\b' + re.escape(s) + r'(\b|-)', texto)}
    r['siglas_sem_explicacao'] = sorted(presentes - explicadas)
    r['diz_o_que_fazer'] = 'o que fazer' in texto.lower()
    r['status_so_por_cor'] = r['situacao_em_texto'] == 0
    return r


async def pagamento(b, v):
    r = {}
    pg = await nova(b, v, 'pagamento', relogio=True)
    texto = await texto_visivel(pg)
    r['total_do_parcelado'] = 'R$ 178,80' in texto
    r['diferenca_em_reais'] = '28,80' in texto
    r['prazo_com_dia_da_semana'] = bool(re.search(r'(segunda|terça|quarta|quinta|sexta)-feira|sábado|domingo', texto))
    r['mudancas_sem_acao_7s'] = await mudancas_sem_acao(pg)
    r['contagem_regressiva'] = await pg.locator('#oferta').count() > 0
    await pg.check("input[value='vista']")
    await pg.click('#form button[type=submit]')
    await pg.clock.run_for(4000)
    r['boleto_visivel_apos_4s'] = bool(re.search(r'\d{20,}|\d{5}\.\d{5}', await texto_visivel(pg)))
    return r


async def atendimento(b, v):
    r = {}
    pg = await nova(b, v, 'atendimento')
    r['canal_escrito_com_pessoa'] = await pg.get_by_role('button', name=re.compile('pessoa', re.I)).count() > 0
    conversa = '#conversa' if v == COM_CLARO else '#chat'
    tentativas = None
    for i in range(1, 6):
        await pg.fill('#texto', 'meu filho precisa de uma declaração de comparecimento')
        await pg.press('#texto', 'Enter')
        await pg.wait_for_timeout(100)
        if re.search(r'pessoa da equipe', await texto_visivel(pg, conversa)):
            tentativas = i
            break
    r['mensagens_ate_oferecer_pessoa'] = tentativas if tentativas else 'nunca (5 tentativas)'
    r['emoji_nas_respostas'] = bool(re.search(r'[\U0001F300-\U0001FAFF]', await texto_visivel(pg, conversa)))
    return r


def servir(pasta, porta):
    """Servidor local só para a medição, em segundo plano."""
    class Silencioso(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass
    servidor = http.server.ThreadingHTTPServer(('localhost', porta), functools.partial(Silencioso, directory=str(pasta)))
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    return servidor


async def main():
    if not (ARGS.pasta / 'portal-de-exemplo').exists():
        raise SystemExit('Páginas não encontradas. Rode antes: python3 portal-de-exemplo/montar_portal.py')
    if not LIGHTHOUSE:
        print('Aviso: Lighthouse não encontrado em avaliacao/node_modules; as notas dele ficam de fora.')
    servidor = servir(ARGS.pasta, ARGS.porta)
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for v in (COM_BARREIRAS, COM_CLARO):
            paginas = {pg: await dados_da_pagina(b, v, pg) for pg in PAGINAS}
            out[v] = {'paginas': paginas, 'geral': await geral(paginas), 'inicio': await inicio(b, v), 'entrar': await entrar(b, v),
                      'agendar': await agendar(b, v), 'consultas': await consultas(b, v), 'exame': await exame(b, v),
                      'pagamento': await pagamento(b, v), 'atendimento': await atendimento(b, v)}
        await b.close()
    servidor.shutdown()
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({v: {k: x for k, x in d.items() if k != 'paginas'} for v, d in out.items()}, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    asyncio.run(main())
