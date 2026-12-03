"""Resume as medidas da avaliação em tabelas: os 34 testes por tarefa e os dados de acessibilidade por página.

Uso (da raiz do repositório, depois de avaliacao/medir.py):
    python3 avaliacao/resumir.py

Lê avaliacao/resultados/medidas.json, grava avaliacao/resultados/resumo.json e
avaliacao/resultados/dados-por-pagina.csv e imprime as tabelas em Markdown
(as mesmas que estão em site/resultados.md).
"""
import csv, json, pathlib, sys

PASTA = pathlib.Path(__file__).resolve().parent / 'resultados'
ENTRADA = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else PASTA / 'medidas.json'
d = json.load(open(ENTRADA))
o, a = d['versao-com-barreiras'], d['versao-com-claro']
NOMES = {'index': 'Início', 'entrar': 'Entrar', 'agendar': 'Marcar consulta', 'consultas': 'Minhas consultas',
         'exame': 'Resultado de exame', 'pagamento': 'Pagamento', 'atendimento': 'Atendimento'}
REGRAS = {'color-contrast': 'contraste', 'label-content-name-mismatch': 'nome acessível diferente do texto', 'target-size': 'alvo pequeno'}

testes = []


def teste(pagina, nome, f):
    (po, to), (pa, ta) = f(o), f(a)
    testes.append({'pagina': pagina, 'tarefa': NOMES.get(pagina, 'Geral'), 'teste': nome,
                   'com_barreiras': {'passou': po, 'texto': to}, 'com_claro': {'passou': pa, 'texto': ta}})


def sim_nao(passou, nao='não', sim='sim'):
    return passou, sim if passou else nao


def axe_txt(v):
    n = v['geral']['violacoes_axe_total']
    if not n:
        return True, '0'
    regras = ', '.join(REGRAS.get(r, r) for r in v['geral']['regras_axe'])
    return False, f'{n} ({regras})'


teste('geral', 'Nenhuma violação do axe-core (7 páginas)', axe_txt)
teste('geral', 'Menu na mesma ordem em todas as páginas',
      lambda v: (v['geral']['ordens_de_menu_diferentes'] == 1, f"{v['geral']['ordens_de_menu_diferentes']} {'ordem' if v['geral']['ordens_de_menu_diferentes'] == 1 else 'ordens'}"))
teste('index', 'Nada muda na tela em 7 s sem ação', lambda v: (v['inicio']['inicio_mudancas_sem_acao_7s'] == 0, f"{v['inicio']['inicio_mudancas_sem_acao_7s']} mudanças"))
teste('index', 'Nenhum pop-up abre sozinho', lambda v: sim_nao(not v['inicio']['inicio_popup_abriu_sozinho'], 'abriu', 'não abre'))
teste('index', 'Nenhum link só com ícone', lambda v: (v['inicio']['inicio_links_so_com_icone'] == 0, f"{v['inicio']['inicio_links_so_com_icone']} links"))
teste('index', 'Nenhuma animação contínua', lambda v: sim_nao(not v['inicio']['inicio_animacao_continua'], 'há', 'não há'))
teste('entrar', 'Sem CAPTCHA', lambda v: sim_nao(not v['entrar']['captcha_exigido'], 'exige', 'não exige'))
teste('entrar', 'Colar na senha funciona', lambda v: sim_nao(not v['entrar']['colar_senha_bloqueado'], 'bloqueado', 'funciona'))
teste('entrar', 'CPF sem pontos aceito', lambda v: sim_nao(v['entrar']['cpf_sem_pontos_aceito']))
teste('entrar', 'Diz em que passo a pessoa está', lambda v: sim_nao(v['entrar']['indica_o_passo'], 'não', 'passo 1 de 2'))
teste('entrar', 'Colar o código do SMS funciona', lambda v: sim_nao(not v['entrar']['colar_codigo_bloqueado'], 'bloqueado', 'funciona'))
teste('entrar', 'Código continua no campo após 70 s', lambda v: sim_nao(v['entrar']['codigo_mantido_apos_70s'], 'apagado'))
teste('agendar', 'No máximo 8 campos por tela', lambda v: (v['agendar']['campos_por_tela_max'] <= 8, f"{v['agendar']['campos_por_tela_max']} campos"))
teste('agendar', 'Dados mantidos após 3 min parado', lambda v: (v['agendar']['campos_mantidos_apos_3min'] == 3, f"{v['agendar']['campos_mantidos_apos_3min']} de 3"))
teste('agendar', 'Dados mantidos após recarregar', lambda v: (v['agendar']['campos_mantidos_apos_recarregar'] == 3, f"{v['agendar']['campos_mantidos_apos_recarregar']} de 3"))
teste('agendar', 'Todo campo com erro tem explicação',
      lambda v: (v['agendar']['campos_com_erro'] > 0 and v['agendar']['campos_com_erro_explicado'] == v['agendar']['campos_com_erro'],
                 f"{v['agendar']['campos_com_erro_explicado']} de {v['agendar']['campos_com_erro']}"))
teste('agendar', 'Valor a pagar em reais', lambda v: sim_nao(v['agendar']['valor_em_reais']))
teste('agendar', 'Confirmação visível após 4 s', lambda v: sim_nao(v['agendar']['confirmacao_visivel_apos_4s'], 'sumiu'))
teste('consultas', 'Pede confirmação antes de cancelar', lambda v: sim_nao(v['consultas']['pede_confirmacao_antes'], 'apaga na hora'))
teste('consultas', 'Cancelamento pode ser desfeito', lambda v: sim_nao(v['consultas']['pode_desfazer']))
teste('consultas', 'Aviso visível após 4 s', lambda v: sim_nao(v['consultas']['aviso_visivel_apos_4s'], 'sumiu'))
teste('consultas', 'Nenhuma sigla sem explicação', lambda v: (not v['consultas']['siglas_sem_explicacao'], f"{len(v['consultas']['siglas_sem_explicacao'])} siglas"))
teste('exame', 'Tem resumo em linguagem simples', lambda v: sim_nao(v['exame']['tem_resumo']))
teste('exame', 'Situação em texto, não só em cor', lambda v: (v['exame']['situacao_em_texto'] == v['exame']['linhas'], f"{v['exame']['situacao_em_texto']} de {v['exame']['linhas']}"))
teste('exame', 'Nenhuma sigla sem explicação', lambda v: (not v['exame']['siglas_sem_explicacao'], f"{len(v['exame']['siglas_sem_explicacao'])} siglas"))
teste('exame', 'Diz o que fazer', lambda v: sim_nao(v['exame']['diz_o_que_fazer']))
teste('pagamento', 'Parcelado mostra o total', lambda v: sim_nao(v['pagamento']['total_do_parcelado']))
teste('pagamento', 'Mostra a diferença em reais', lambda v: sim_nao(v['pagamento']['diferenca_em_reais']))
teste('pagamento', 'Prazo com dia da semana', lambda v: sim_nao(v['pagamento']['prazo_com_dia_da_semana'], 'só 15/12'))
teste('pagamento', 'Sem contagem regressiva', lambda v: sim_nao(not v['pagamento']['contagem_regressiva'], 'há', 'não há'))
teste('pagamento', 'Código do boleto visível após 4 s', lambda v: sim_nao(v['pagamento']['boleto_visivel_apos_4s'], 'sumiu'))
teste('atendimento', 'Canal por escrito com uma pessoa', lambda v: sim_nao(v['atendimento']['canal_escrito_com_pessoa'], 'só telefone'))
teste('atendimento', 'Robô passa para uma pessoa',
      lambda v: (isinstance(v['atendimento']['mensagens_ate_oferecer_pessoa'], int),
                 f"após {v['atendimento']['mensagens_ate_oferecer_pessoa']} mensagens" if isinstance(v['atendimento']['mensagens_ate_oferecer_pessoa'], int) else 'nunca, em 5 tentativas'))
teste('atendimento', 'Respostas sem emoji no lugar de palavras', lambda v: sim_nao(not v['atendimento']['emoji_nas_respostas'], 'com emoji', 'sem emoji'))

paginas = []
for p, nome in NOMES.items():
    linha = {'pagina': p, 'nome': nome}
    for vn, v in (('com_barreiras', o), ('com_claro', a)):
        x = v['paginas'][p]
        meus = [t for t in testes if t['pagina'] == p]
        linha[vn] = {'lighthouse': x['lighthouse']['nota'] if x['lighthouse'] else None, 'axe': x['axe_ocorrencias'],
                     'axe_regras': [r['id'] for r in x['axe']], 'htmlcs_erros': x['htmlcs']['erros'], 'htmlcs_avisos': x['htmlcs']['avisos'],
                     'palavras': x['palavras'], 'menor_fonte_px': x['menor_fonte_px'], 'controles_so_com_icone': x['controles_so_com_icone'],
                     'mudancas_sem_acao_7s': x['mudancas_sem_acao_7s'],
                     'testes': len(meus), 'testes_reprovados': sum(1 for t in meus if not t[vn]['passou'])}
    paginas.append(linha)

totais = {}
for vn, v in (('com_barreiras', o), ('com_claro', a)):
    totais[vn] = {'testes_aprovados': sum(1 for t in testes if t[vn]['passou']), 'testes': len(testes),
                  'lighthouse_media': v['geral'].get('lighthouse_media'), 'lighthouse_min': v['geral'].get('lighthouse_min'),
                  'lighthouse_max': max(p[vn]['lighthouse'] for p in paginas),
                  'axe': v['geral']['violacoes_axe_total'], 'htmlcs_erros': v['geral']['erros_htmlcs_total'],
                  'axe_por_regra': {}}
    for x in v['paginas'].values():
        for r in x['axe']:
            totais[vn]['axe_por_regra'][r['id']] = totais[vn]['axe_por_regra'].get(r['id'], 0) + r['ocorrencias']
totais['flesch'] = {'agendar': [o['agendar']['legibilidade']['indice'], a['agendar']['legibilidade']['indice']],
                    'exame': [o['exame']['legibilidade_primeiro_texto']['indice'], a['exame']['legibilidade_primeiro_texto']['indice']]}

json.dump({'testes': testes, 'paginas': paginas, 'totais': totais}, open(PASTA / 'resumo.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(PASTA / 'dados-por-pagina.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.writer(f, delimiter=';')
    w.writerow(['Página', 'Versão', 'Lighthouse (0-100)', 'axe-core: ocorrências', 'axe-core: regras', 'HTML_CodeSniffer: erros', 'HTML_CodeSniffer: avisos',
                'Testes do CLARO reprovados', 'Testes do CLARO na página', 'Palavras', 'Menor fonte (px)', 'Controles só com ícone', 'Mudanças sem ação em 7 s'])
    for p in paginas:
        for vn in ('com_barreiras', 'com_claro'):
            x = p[vn]
            w.writerow([p['nome'], {'com_barreiras': 'com barreiras', 'com_claro': 'com o CLARO'}[vn], x['lighthouse'], x['axe'], ' '.join(x['axe_regras']), x['htmlcs_erros'], x['htmlcs_avisos'],
                        x['testes_reprovados'], x['testes'], x['palavras'], x['menor_fonte_px'], x['controles_so_com_icone'], x['mudancas_sem_acao_7s']])

# Markdown
print('| Página | Lighthouse | axe-core | HTML_CodeSniffer | Testes do CLARO reprovados |')
print('|---|---|---|---|---|')
for p in paginas:
    O, A = p['com_barreiras'], p['com_claro']
    print(f"| {p['nome']} | {O['lighthouse']} → {A['lighthouse']} | {O['axe']} → {A['axe']} | {O['htmlcs_erros']} → {A['htmlcs_erros']} | {O['testes_reprovados']} de {O['testes']} → {A['testes_reprovados']} de {A['testes']} |")
print()
ult = None
for t in testes:
    nome = t['tarefa'] if t['tarefa'] != ult else ''
    ult = t['tarefa']
    mo = ('✓ ' if t['com_barreiras']['passou'] else '✗ ') + t['com_barreiras']['texto']
    ma = ('✓ ' if t['com_claro']['passou'] else '✗ ') + t['com_claro']['texto']
    print(f"| {nome} | {t['teste']} | {mo} | {ma} |")
print()
print(json.dumps(totais, ensure_ascii=False))
