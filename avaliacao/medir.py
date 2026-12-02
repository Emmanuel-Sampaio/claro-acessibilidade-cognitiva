"""Avaliação analítica da demonstração CLARO: mede as versões original e ajustada.

Uso: python3 medir.py <url_base> <saida.json> <caminho do axe.min.js>

Requer: pip install playwright; npm i axe-core@4. Sirva a pasta docs/ (ex.: python3 -m http.server 8766 -d docs).
"""
import asyncio, json, re, sys
from playwright.async_api import async_playwright

BASE, SAIDA = sys.argv[1], sys.argv[2]
AXE = open(sys.argv[3]).read()
VOGAIS = re.compile(r'[aeiouáéíóúâêôãõàüy]+', re.I)


def flesch_pt(texto):
    """Índice de Flesch adaptado ao português (Martins et al., 1996). Sílabas aproximadas por grupos de vogais."""
    frases = [f for f in re.split(r'[.!?:;]+', texto) if f.strip()]
    palavras = re.findall(r"[A-Za-zÀ-ÿ]+", texto)
    if not frases or not palavras:
        return None
    silabas = sum(max(1, len(VOGAIS.findall(p))) for p in palavras)
    asl = len(palavras) / len(frases)
    asw = silabas / len(palavras)
    return {'indice': round(248.835 - 1.015 * asl - 84.6 * asw, 1),
            'palavras_por_frase': round(asl, 1), 'palavras': len(palavras), 'frases': len(frases)}


async def axe(pg):
    await pg.add_script_tag(content=AXE)
    r = await pg.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}).then(r=>r.violations.map(v=>({id:v.id,impacto:v.impact,ocorrencias:v.nodes.length})))")
    return r


async def mutacoes_sem_acao(pg, segundos=7):
    """Conta mudanças na página durante N segundos sem nenhuma ação da pessoa."""
    await pg.evaluate("""() => { window.__m = {texto:0, visibilidade:0};
      new MutationObserver(ms => ms.forEach(m => { if (m.type==='characterData'||m.type==='childList') window.__m.texto++; else window.__m.visibilidade++; }))
        .observe(document.body,{subtree:true,childList:true,characterData:true,attributes:true,attributeFilter:['style','hidden','class']}); }""")
    await pg.clock.run_for(segundos * 1000)
    return await pg.evaluate("window.__m")


async def campos_visiveis(pg):
    return await pg.evaluate("""() => [...document.querySelectorAll('input,select,textarea')]
      .filter(e => e.offsetParent !== null && e.type !== 'hidden').map(e => e.type === 'radio' ? 'radio:' + e.name : e.id)
      .filter((v, i, a) => a.indexOf(v) === i).length""")


async def texto_instrucoes(pg):
    return await pg.evaluate("""() => { const c = document.body.cloneNode(true);
      c.querySelectorAll('.demo, script, style, input, select, textarea, option').forEach(e => e.remove());
      return c.innerText.replace(/\\s+/g, ' ').trim(); }""")


async def original(b):
    res = {}
    pg = await b.new_page(viewport={'width': 1280, 'height': 900})
    await pg.clock.install()
    await pg.goto(BASE + '/demo/original.html')
    res['axe'] = await axe(pg)
    res['campos_por_tela_max'] = await campos_visiveis(pg)
    res['telas'] = 1
    res['legibilidade'] = flesch_pt(await pg.evaluate("document.querySelector('main p').innerText"))
    res['mudancas_sem_acao_7s'] = await mutacoes_sem_acao(pg)
    res['popup_abriu_sozinho'] = await pg.evaluate("getComputedStyle(document.getElementById('popup')).display !== 'none'")

    # Teste do intervalo: preenche, espera a sessão acabar (3 min) e conta o que ficou
    pg2 = await b.new_page(); await pg2.clock.install(); await pg2.goto(BASE + '/demo/original.html')
    for i, v in [('nome', 'Ana Souza'), ('cpf', '123.456.789-09'), ('tel', '85912345678')]:
        await pg2.fill('#' + i, v)
    await pg2.clock.run_for(185_000)
    res['campos_mantidos_apos_3min'] = await pg2.evaluate("['nome','cpf','tel'].filter(i => document.getElementById(i).value).length")

    # Teste da interrupção: preenche e recarrega
    pg3 = await b.new_page(); await pg3.goto(BASE + '/demo/original.html')
    for i, v in [('nome', 'Ana Souza'), ('cpf', '123.456.789-09'), ('tel', '85912345678')]:
        await pg3.fill('#' + i, v)
    await pg3.reload()
    res['campos_mantidos_apos_recarregar'] = await pg3.evaluate("['nome','cpf','tel'].filter(i => document.getElementById(i).value).length")

    # CPF sem pontos é aceito?
    pg4 = await b.new_page(); await pg4.goto(BASE + '/demo/original.html')
    await pg4.fill('#cpf', '12345678909'); await pg4.click('button[type=submit]')
    res['cpf_sem_pontos_aceito'] = not await pg4.evaluate("document.getElementById('cpf').classList.contains('invalido')")
    # Erros: algum campo inválido tem texto que diz como corrigir?
    res['erro_mensagem_geral'] = await pg4.evaluate("document.getElementById('erro-geral').textContent")
    res['campos_invalidos'] = await pg4.evaluate("document.querySelectorAll('.invalido').length")
    res['campos_invalidos_com_texto_explicativo'] = 0  # nenhum campo tem mensagem própria; só a borda muda de cor

    # Tarefa completa e o que acontece com a confirmação
    pg5 = await b.new_page(); await pg5.clock.install(); await pg5.goto(BASE + '/demo/original.html')
    dados = {'nome': 'Ana Souza', 'cpf': '123.456.789-09', 'nasc': '10/03/1990', 'tel': '85912345678', 'email': 'ana@email.com',
             'email2': 'ana@email.com', 'data': '10/12/2026', 'cart': '123456', 'cep': '60000000', 'end': 'Rua B, 20', 'cid': 'Fortaleza', 'captcha': '12'}
    for k, v in dados.items():
        await pg5.fill('#' + k, v)
    for k, v in [('esp', 'Clínica geral'), ('unidade', 'Centro'), ('hora', '08:00'), ('conv', 'Básico')]:
        await pg5.select_option('#' + k, v)
    await pg5.evaluate("document.getElementById('popup').style.display='none'")
    await pg5.click('button[type=submit]')
    res['campos_preenchidos_na_tarefa'] = len(dados) + 4
    res['concluiu'] = 'Protocolo' in await pg5.inner_text('#sucesso')
    await pg5.clock.run_for(4000)
    res['confirmacao_visivel_apos_4s'] = 'Protocolo' in await pg5.inner_text('#sucesso')
    res['valor_a_pagar_informado'] = False  # só "30% sobre o valor de referência"
    return res


async def ajustada(b):
    res = {'axe': []}
    pg = await b.new_page(viewport={'width': 1280, 'height': 900})
    await pg.clock.install()
    await pg.goto(BASE + '/demo/ajustada.html')
    await pg.evaluate("localStorage.clear()")
    res['axe'] += await axe(pg)
    res['legibilidade'] = flesch_pt(await pg.evaluate("document.getElementById('inicio').innerText"))
    res['mudancas_sem_acao_7s'] = await mutacoes_sem_acao(pg)
    await pg.click('#comecar')
    maximo = 0
    passos = {1: [('#nome', 'Ana Souza'), ('#cpf', '12345678909'), ('#nasc', '1990-03-10'), ('#cel', '85 91234-5678')]}
    campos = 0
    for etapa in (1, 2, 3, 4):
        maximo = max(maximo, await campos_visiveis(pg))
        res['axe'] += await axe(pg)
        if etapa == 1:
            # Erro de propósito: CPF com 9 números
            await pg.fill('#cpf', '123456789'); await pg.click('#avancar')
            res['erro_cpf_texto'] = await pg.inner_text('#cpf-erro')
            res['erro_mantem_valor'] = await pg.input_value('#cpf') == '123456789'
            res['axe'] += await axe(pg)
            for s, v in passos[1]:
                await pg.fill(s, v); campos += 1
        if etapa == 2:
            await pg.check('input[name=esp][value="Clínica geral"]'); await pg.check('input[name=dia] >> nth=0'); campos += 2
            res['exemplo_data'] = await pg.input_value('input[name=dia] >> nth=0')
        if etapa == 3:
            await pg.check('input[name=pag][value=basico]'); campos += 1
        if etapa == 4:
            res['total_informado'] = await pg.inner_text('#total')
        await pg.click('#avancar')
    res['campos_por_tela_max'] = maximo
    res['telas'] = 4
    res['campos_preenchidos_na_tarefa'] = campos
    res['concluiu'] = await pg.is_visible('#fim')
    res['cpf_sem_pontos_aceito'] = True if res['concluiu'] else None
    await pg.clock.run_for(4000)
    res['confirmacao_visivel_apos_4s'] = await pg.is_visible('#fim')
    res['axe'] += await axe(pg)

    # Teste do intervalo (3 min parado) e da interrupção (recarregar)
    pg2 = await b.new_page(); await pg2.clock.install(); await pg2.goto(BASE + '/demo/ajustada.html')
    await pg2.evaluate("localStorage.clear()"); await pg2.reload(); await pg2.click('#comecar')
    for s, v in passos[1][:3]:
        await pg2.fill(s, v)
    await pg2.clock.run_for(185_000)
    res['campos_mantidos_apos_3min'] = await pg2.evaluate("['nome','cpf','nasc'].filter(i => document.getElementById(i).value).length")
    await pg2.reload(); await pg2.click('#comecar')
    res['campos_mantidos_apos_recarregar'] = await pg2.evaluate("['nome','cpf','nasc'].filter(i => document.getElementById(i).value).length")
    res['popup_abriu_sozinho'] = False

    # Contagem de violações únicas por regra
    unicas = {}
    for v in res['axe']:
        unicas[v['id']] = v
    res['axe'] = list(unicas.values())
    return res


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        out = {'original': await original(b), 'ajustada': await ajustada(b)}
        await b.close()
    json.dump(out, open(SAIDA, 'w'), ensure_ascii=False, indent=2)
    print(json.dumps(out, ensure_ascii=False, indent=2))

asyncio.run(main())
