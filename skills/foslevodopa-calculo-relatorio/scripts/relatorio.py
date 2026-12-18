"""Relatório médico para a operadora, no modelo do autor (assets/modelo-relatorio-vyalev.docx).

Como funciona: o modelo é aberto como está e só os trechos variáveis — os que
nele aparecem em vermelho com fundo amarelo — são reescritos. Texto fixo,
estilos, fontes, numeração e referências ficam como no modelo; nada de texto
clínico novo é inventado.

Convenção de saída (a mesma do modelo):
- dado preenchido pela skill → texto normal, preto;
- dado que o médico completa depois (os protegidos pela LGPD: nome do paciente,
  e o que não foi informado) → vermelho, negrito, fundo amarelo, entre
  colchetes. O médico abre o .docx, completa e apaga o destaque.

O nome do paciente NUNCA entra no caso nem no arquivo: ele sai sempre como
campo a preencher.
"""
import datetime
import re
import zipfile
from xml.sax.saxutils import escape

import motor as M

ORDEM_RPR = ['rStyle', 'rFonts', 'b', 'bCs', 'i', 'iCs', 'caps', 'smallCaps', 'strike', 'dstrike', 'outline',
             'shadow', 'emboss', 'imprint', 'noProof', 'snapToGrid', 'vanish', 'webHidden', 'color', 'spacing',
             'w', 'kern', 'position', 'sz', 'szCs', 'highlight', 'u', 'effect', 'bdr', 'shd', 'fitText',
             'vertAlign', 'rtl', 'cs', 'em', 'lang', 'eastAsianLayout', 'specVanish', 'oMath']

CAMPO = 'campo'      # a preencher pelo médico (amarelo)
NEGRITO = 'b'
NORMAL = 'n'
MANTER = 'm'         # o estilo do próprio modelo (rótulos de tabela), sem o amarelo


# ---------------------------------------------------------------------------
# XML: elementos de topo, parágrafos, runs
# ---------------------------------------------------------------------------

def _fim_do_elemento(xml, inicio, tag):
    profundidade = 0
    for m in re.compile(r'<(/?)%s\b[^>]*?(/?)>' % tag).finditer(xml, inicio):
        if m.group(2) == '/':
            if profundidade == 0:
                return m.end()
            continue
        profundidade += 1 if m.group(1) == '' else -1
        if profundidade == 0:
            return m.end()
    raise ValueError(f'elemento {tag} sem fechamento')


def elementos_de_topo(corpo):
    pos, saida = 0, []
    while pos < len(corpo):
        m = re.compile(r'<(w:p|w:tbl|w:sectPr)\b').search(corpo, pos)
        if not m:
            break
        tag = m.group(1)
        fim = corpo.index('</w:sectPr>', m.start()) + 11 if tag == 'w:sectPr' else _fim_do_elemento(corpo, m.start(), tag)
        saida.append([tag, corpo[m.start():fim]])
        pos = fim
    return saida


def texto_de(xml):
    return ''.join(re.findall(r'<w:t(?:\s[^>]*)?>([^<]*)</w:t>', xml))


def _filhos_rpr(rpr_interno):
    filhos = []
    for m in re.finditer(r'<w:(\w+)\b[^>]*?(?:/>|>.*?</w:\1>)', rpr_interno, flags=re.S):
        filhos.append((m.group(1), m.group(0)))
    return filhos


def _montar_rpr(filhos):
    ordem = {nome: i for i, nome in enumerate(ORDEM_RPR)}
    filhos = sorted(filhos, key=lambda f: ordem.get(f[0], 999))
    return '<w:rPr>' + ''.join(x for _n, x in filhos) + '</w:rPr>'


def _rpr_variantes(rpr):
    """(normal, negrito, campo) a partir do rPr de um run do modelo."""
    interno = re.search(r'<w:rPr>(.*?)</w:rPr>', rpr or '', flags=re.S)
    filhos = [f for f in _filhos_rpr(interno.group(1) if interno else '')
              if f[0] not in ('highlight', 'b', 'bCs', 'color')]
    preto = ('color', '<w:color w:val="000000" />')
    normal = _montar_rpr(filhos + [preto])
    negrito = _montar_rpr(filhos + [preto, ('b', '<w:b />'), ('bCs', '<w:bCs />')])
    campo = _montar_rpr(filhos + [('color', '<w:color w:val="EE0000" />'), ('b', '<w:b />'), ('bCs', '<w:bCs />'),
                                  ('highlight', '<w:highlight w:val="yellow" />')])
    manter = (rpr or '<w:rPr></w:rPr>')
    manter = re.sub(r'<w:highlight w:val="\w+"\s*/>', '', manter).replace('w:val="EE0000"', 'w:val="000000"')
    return {NORMAL: normal, NEGRITO: negrito, CAMPO: campo, MANTER: manter}


def _run(texto, rpr):
    return f'<w:r>{rpr}<w:t xml:space="preserve">{escape(texto)}</w:t></w:r>'


def reescrever_paragrafo(p_xml, segmentos):
    """Troca os runs do parágrafo pelos segmentos [(texto, tipo)], mantendo o pPr."""
    abertura = re.match(r'<w:p\b[^>]*>', p_xml).group(0)
    ppr = re.search(r'<w:pPr>.*?</w:pPr>', p_xml, flags=re.S)
    ppr = ppr.group(0) if ppr else ''
    # A marca de parágrafo também era amarela no modelo: fica neutra.
    ppr = re.sub(r'<w:highlight w:val="\w+"\s*/>', '', ppr)
    ppr = ppr.replace('w:val="EE0000"', 'w:val="000000"')
    # O rPr mais completo do parágrafo: no modelo, o primeiro run às vezes vem
    # sem a fonte e o tamanho, e o texto sairia na fonte padrão do Word.
    rprs = re.findall(r'<w:r\b[^>]*>\s*(<w:rPr>.*?</w:rPr>)', p_xml, flags=re.S)
    melhor = max(rprs, key=lambda r: len(re.findall(r'<w:\w+', r)), default='')
    variantes = _rpr_variantes(melhor)
    runs = ''.join(_run(t, variantes[tipo]) for t, tipo in segmentos if t)
    return f'{abertura}{ppr}{runs}</w:p>'


def reescrever_celula(tc_xml, segmentos):
    paragrafos = list(re.finditer(r'<w:p\b.*?</w:p>', tc_xml, flags=re.S))
    primeiro = paragrafos[0]
    novo = reescrever_paragrafo(primeiro.group(0), segmentos)
    resto_inicio = paragrafos[-1].end()
    return tc_xml[:primeiro.start()] + novo + tc_xml[resto_inicio:]


def linhas_da_tabela(tbl_xml):
    return [m for m in re.finditer(r'<w:tr\b.*?</w:tr>', tbl_xml, flags=re.S)]


def celulas(tr_xml):
    return [m for m in re.finditer(r'<w:tc>.*?</w:tc>', tr_xml, flags=re.S)]


def preencher_linha(tr_xml, valores):
    """valores: lista (uma por célula) de segmentos, ou None para manter a célula."""
    partes, pos = [], 0
    for cel, segs in zip(celulas(tr_xml), valores):
        partes.append(tr_xml[pos:cel.start()])
        partes.append(cel.group(0) if segs is None else reescrever_celula(cel.group(0), segs))
        pos = cel.end()
    partes.append(tr_xml[pos:])
    return ''.join(partes)


def reconstruir_tabela(tbl_xml, cabecalhos, linhas_novas):
    """Mantém as `cabecalhos` primeiras linhas e põe uma linha por item de `linhas_novas`.

    As linhas novas copiam a 1ª e a 2ª linha de dados do modelo, alternando —
    preserva o zebrado quando há.
    """
    trs = linhas_da_tabela(tbl_xml)
    prototipos = [m.group(0) for m in trs[cabecalhos:cabecalhos + 2]] or [trs[-1].group(0)]
    cabeca = tbl_xml[:trs[cabecalhos].start()] if len(trs) > cabecalhos else tbl_xml[:trs[-1].end()]
    rodape = tbl_xml[trs[-1].end():]
    novas = ''.join(preencher_linha(prototipos[i % len(prototipos)], valores) for i, valores in enumerate(linhas_novas))
    return cabeca + novas + rodape


# ---------------------------------------------------------------------------
# Gênero gramatical (o modelo está no masculino)
# ---------------------------------------------------------------------------

_FEMININO = [
    (r'\bO paciente\b', 'A paciente'), (r'\bo paciente\b', 'a paciente'), (r'\bdo paciente\b', 'da paciente'),
    (r'\bao paciente\b', 'à paciente'), (r'\bpelo paciente\b', 'pela paciente'), (r'\bno paciente\b', 'na paciente'),
    (r'\bportador\b', 'portadora'), (r'\besclarecido\b', 'esclarecida'),
]


def flexionar(texto, sexo):
    if sexo != 'F':
        return texto
    for padrao, troca in _FEMININO:
        texto = re.sub(padrao, troca, texto)
    return texto


def flexionar_xml(xml, sexo):
    if sexo != 'F':
        return xml
    return re.sub(r'(<w:t(?:\s[^>]*)?>)([^<]*)(</w:t>)',
                  lambda m: m.group(1) + flexionar(m.group(2), sexo) + m.group(3), xml)


# ---------------------------------------------------------------------------
# Textos-padrão do modelo (usados quando o médico não muda)
# ---------------------------------------------------------------------------

PADRAO = {
    'criterios': ('bradicinesia associada a tremor de repouso e/ou rigidez, de início assimétrico, e resposta clara '
                  'e sustentada à levodopa'),
    'quadro_atual': ('Atualmente o quadro é de doença de Parkinson em fase avançada, com flutuações motoras '
                     'incapacitantes a despeito de tratamento oral otimizado. A janela terapêutica está estreitada: '
                     'aumentar a dose oral para reduzir o tempo OFF desencadeia discinesias, e reduzi-la reconduz '
                     'ao OFF.'),
    'impacto': ('flutuações motoras e discinesias refratárias ao tratamento oral otimizado, com perda de '
                'previsibilidade da resposta motora ao longo do dia e repercussão sobre a autonomia nas atividades '
                'diárias'),
    'riscos': ['Risco de queda e de fratura, agravado pelos períodos OFF e pelo OFF imprevisível.'],
    'alternativas_intro': ('O paciente percorreu as alternativas farmacológicas disponíveis para a doença de '
                           'Parkinson, em doses adequadas e por períodos suficientes, sem controle das flutuações. '
                           'Registram-se, para cada fármaco, a dose atingida, o tempo de uso e o motivo do insucesso, '
                           'da intolerância ou do não uso:'),
    'dbs': 'recusada pelo paciente, que não deseja submeter-se a procedimento invasivo',
    'ablativa': ('não indicada — os sintomas são bilaterais, e a lesão estereotáxica unilateral não contempla o '
                 'quadro'),
    'fonte_dados': 'avaliação clínica em consultório',
    'especialidade': 'Neurologia · Distúrbios do Movimento',
    'titulo_assinatura': 'Neurologista — Distúrbios do Movimento',
    'qualificacao_adi': 'Neurologista especialista em distúrbios do movimento',
}


def _c(texto):
    return [(texto, CAMPO)]


def _n(texto):
    return [(texto, NORMAL)]


def _m(texto):
    return [(texto, MANTER)]


def _hoje(caso):
    data = (caso.get('relatorio') or {}).get('data')
    if data:
        return data
    return datetime.date.today().strftime('%d/%m/%Y')


def _ano_relatorio(caso):
    data = _hoje(caso)
    m = re.search(r'(\d{4})$', data)
    return int(m.group(1)) if m else datetime.date.today().year


def _dose_diaria(linha):
    mg_dia = linha['mg_dia']
    if linha['codigo'] in ('levodopa_li', 'levodopa_lc', 'levodopa_entacapona', 'levodopa_dupla', 'levodopa_er',
                           'levodopa_inalada', 'lcig'):
        texto = f'{M.br(mg_dia)} mg de levodopa'
        if linha['periodo'] == 'noturna':
            texto += ' (dose noturna)'
        elif linha['periodo'] == 'resgate':
            texto += ' (resgate)'
        return texto
    if linha['codigo'] == 'foslevodopa_sc':
        return f'{M.br(mg_dia)} mg de foslevodopa'
    return f'{M.br(mg_dia)} mg'


# ---------------------------------------------------------------------------
# O relatório
# ---------------------------------------------------------------------------

def gerar(caso, modelo, saida):
    calc = M.calcular_tudo(caso)
    ledd, inf = calc['ledd'], calc['infusao']
    if inf is None:
        raise M.EntradaInvalida('Sem a infusão calculada não há relatório: ' + (calc['erro_infusao'] or
                                'o EL da bula é zero.'))
    pac = caso.get('paciente') or {}
    cli = caso.get('clinico') or {}
    med = caso.get('medico') or {}
    rel = caso.get('relatorio') or {}
    sexo = (pac.get('sexo') or 'M').upper()[:1]
    pendencias = ['nome do paciente (cabeçalho, item 1 e item 13)']

    def campo_ou(valor, rotulo):
        if valor in (None, ''):
            pendencias.append(rotulo)
            return _c(f'[{rotulo}]')
        return _n(str(valor))

    with zipfile.ZipFile(modelo) as z:
        doc = z.read('word/document.xml').decode('utf-8')
        partes = {n: z.read(n) for n in z.namelist()}

    abre, fecha = doc.index('<w:body>') + 8, doc.index('</w:body>')
    corpo = doc[abre:fecha]
    els = elementos_de_topo(corpo)

    def achar(prefixo, tag='w:p', depois=0):
        for i, (t, x) in enumerate(els):
            if i >= depois and t == tag and texto_de(x).strip().startswith(prefixo):
                return i
        raise ValueError(f'trecho do modelo não encontrado: {prefixo!r}')

    def tabela_apos(i):
        for j in range(i + 1, len(els)):
            if els[j][0] == 'w:tbl':
                return j
        raise ValueError('tabela não encontrada')

    nome_paciente = '[Nome do paciente]'
    data_rel = _hoje(caso)
    nome_medico = med.get('nome')
    crm = med.get('crm')
    uf = (med.get('uf') or '').upper()
    rqe = med.get('rqe')

    # --- cabeçalho (tabela 1) ---
    i_cab = achar('Paciente', 'w:tbl')
    tbl = els[i_cab][1]
    trs = linhas_da_tabela(tbl)
    valores = [
        [None, _c(nome_paciente)],
        [None, _n('Doença de Parkinson idiopática, em fase avançada — CID-10 G20')],
        [None, campo_ou(nome_medico, 'Nome do médico')],
        [None, _n(med.get('especialidade') or PADRAO['especialidade'])],
        [None, _n(data_rel)],
    ]
    novo = tbl
    for tr, val in reversed(list(zip(trs, valores))):
        if val is None:
            continue
        novo = novo[:tr.start()] + preencher_linha(tr.group(0), val) + novo[tr.end():]
    els[i_cab][1] = novo

    # --- 1. diagnóstico ---
    ano_dx = pac.get('ano_diagnostico')
    i1 = achar('O paciente Nome do paciente')
    if ano_dx:
        anos = _ano_relatorio(caso) - int(ano_dx)
        evolucao = (f'São {anos} anos de evolução.' if anos > 1 else
                    ('É 1 ano de evolução.' if anos == 1 else 'Há menos de 1 ano de evolução.'))
        segs_dx = [(str(ano_dx), NORMAL)]
    else:
        pendencias.append('ano do diagnóstico')
        evolucao = None
        segs_dx = _c('[ano do diagnóstico]')
    segs = ([('O paciente ', NORMAL), (nome_paciente, CAMPO),
             (', portador de doença de Parkinson idiopática (CID-10 G20), diagnosticada em ', NORMAL)]
            + segs_dx
            + [(' com base em ' + (cli.get('criterios_diagnosticos') or PADRAO['criterios'])
                + ', segundo os critérios clínicos da Movement Disorder Society. ', NORMAL)])
    segs += [(evolucao, NORMAL)] if evolucao else [('[tempo de evolução]', CAMPO)]
    els[i1][1] = reescrever_paragrafo(els[i1][1], [(flexionar(t, sexo), k) for t, k in segs])
    i1b = achar('Atualmente o quadro')
    els[i1b][1] = reescrever_paragrafo(els[i1b][1], _n(flexionar(cli.get('quadro_atual') or PADRAO['quadro_atual'], sexo)))

    # --- 2. flutuações ---
    i2 = achar('Tempo OFF diário', 'w:tbl')
    tomadas = cli.get('tomadas_levodopa_dia') or ledd['tomadas_levodopa_vigilia'] or None
    linhas2 = [
        [_m('Tempo OFF diário'), campo_ou(f'{M.br(cli["off_h_dia"])} h/dia' if cli.get('off_h_dia') not in (None, '') else None,
                                          'tempo OFF diário')],
        [_m('Tomadas de levodopa por dia'), campo_ou(tomadas, 'tomadas de levodopa por dia')],
        [_m('Fonte dos dados'), _n(cli.get('fonte_dados') or PADRAO['fonte_dados'])],
    ]
    for rotulo, chave, sufixo in (('Discinesia incômoda', 'discinesia_h_dia', ' h/dia'),
                                  ('Acinesia matinal', 'acinesia_matinal', ''),
                                  ('Estágio de Hoehn e Yahr', 'hoehn_yahr', ''),
                                  ('MDS-UPDRS parte III (ON / OFF)', 'updrs_iii', '')):
        valor = cli.get(chave)
        if valor not in (None, ''):
            if isinstance(valor, bool):
                valor = 'presente' if valor else 'ausente'
            linhas2.append([_m(rotulo), _n(f'{M.br(valor) if isinstance(valor, (int, float)) else valor}{sufixo}')])
    els[i2][1] = reconstruir_tabela(els[i2][1], 0, linhas2)

    i_imp = achar('Impacto funcional')
    els[i_imp][1] = reescrever_paragrafo(els[i_imp][1], [('Impacto funcional: ', NORMAL),
                                                         (cli.get('impacto_funcional') or PADRAO['impacto'], NEGRITO)])
    i_riscos = achar('O quadro atual expõe')
    i_risco1 = achar('Risco de queda', depois=i_riscos)
    riscos = cli.get('riscos')
    if riscos is None:
        riscos = PADRAO['riscos']
    if riscos:
        els[i_riscos][1] = reescrever_paragrafo(els[i_riscos][1], _n(flexionar(
            'O quadro atual expõe o paciente a riscos concretos:', sexo)))
        prototipo = els[i_risco1][1]
        els[i_risco1][1] = ''.join(reescrever_paragrafo(prototipo, _n(flexionar(r, sexo))) for r in riscos)
    else:
        els[i_riscos][1] = ''
        els[i_risco1][1] = ''

    # --- 4.1 esquema em uso ---
    i41 = achar('Fármaco e apresentação', 'w:tbl')
    entrada = {i: l for i, l in enumerate(caso.get('medicamentos') or [])}
    linhas41 = []
    for i, linha in enumerate(ledd['linhas']):
        original = entrada.get(i, {})
        dose_tomada = original.get('dose_tomada_texto') or f'{M.br(linha["mg_por_tomada"])} mg'
        linhas41.append([_n(linha['descricao']), _n(dose_tomada), _n(str(linha['tomadas_dia'])),
                         _n(_dose_diaria(linha))])
    els[i41][1] = reconstruir_tabela(els[i41][1], 1, linhas41)

    i_el = achar('Dose equivalente de levodopa (EL)')
    segs_el = [('Dose equivalente de levodopa (EL): ', NORMAL), (M.br(M.mg_int(inf['el'])), NEGRITO),
               (' mg/dia, em ', NORMAL)]
    segs_el += [(str(tomadas), NEGRITO)] if tomadas else [('[nº de tomadas]', CAMPO)]
    segs_el += [(' tomadas diárias.', NORMAL)]
    els[i_el][1] = reescrever_paragrafo(els[i_el][1], segs_el)

    # --- 4.2 alternativas ---
    i42i = achar('O paciente percorreu')
    els[i42i][1] = reescrever_paragrafo(els[i42i][1], _n(flexionar(cli.get('alternativas_intro') or
                                                                    PADRAO['alternativas_intro'], sexo)))
    i42 = achar('Fármaco', 'w:tbl', depois=i42i)
    alternativas = cli.get('alternativas')
    linhas42 = []
    if alternativas:
        for alt in alternativas:
            linhas42.append([campo_ou(alt.get('farmaco'), 'fármaco'), campo_ou(alt.get('dose'), 'dose atingida'),
                             campo_ou(alt.get('periodo'), 'período de uso'),
                             campo_ou(alt.get('resultado'), 'resultado ou motivo')])
    else:
        pendencias.append('resultado de cada alternativa (item 4.2)')
        for linha in ledd['linhas']:
            linhas42.append([_n(linha['descricao']), _n(_dose_diaria(linha) + '/dia'), _n('em uso'),
                             _c('[resultado ou motivo da suspensão]')])
    els[i42][1] = reconstruir_tabela(els[i42][1], 1, linhas42)

    # --- 5. alternativas cirúrgicas ---
    i5 = achar('Estimulação cerebral profunda', 'w:tbl')
    trs = linhas_da_tabela(els[i5][1])
    t5 = els[i5][1]
    abl = flexionar(cli.get('ablativa') or PADRAO['ablativa'], sexo)
    dbs = flexionar(cli.get('dbs') or PADRAO['dbs'], sexo)
    t5 = t5[:trs[1].start()] + preencher_linha(trs[1].group(0), [None, _n(abl)]) + t5[trs[1].end():]
    t5 = t5[:trs[0].start()] + preencher_linha(trs[0].group(0), [None, _n(dbs)]) + t5[trs[0].end():]
    els[i5][1] = t5

    # --- 8. posologia ---
    i8 = achar('Dose equivalente de levodopa (EL)', 'w:tbl')
    el_txt = f'{M.br(M.mg_int(inf["el"]))} mg/dia'
    if inf['conversao'] != '1':
        el_txt += f' (convertida a {inf["conversao"]} na taxa inicial, escolha clínica fora da bula)'
    linhas8 = [[_m('Dose equivalente de levodopa (EL)'), _n(el_txt)],
               [_m(f'Taxa basal ({inf["horas_vigilia"]} h de vigília)'), _n(f'{M.br(inf["basal"], 2)} mL/h')]]
    if inf['baixa'] is not None:
        rotulo = 'Taxa baixa — período noturno' if inf['horas_baixa'] else 'Taxa baixa'
        texto = f'{M.br(inf["baixa"], 2)} mL/h (cerca de {inf["baixa_pct"]}% abaixo da basal)'
        if inf['horas_baixa']:
            texto += f', por cerca de {inf["horas_baixa"]} h/dia'
        linhas8.append([_m(rotulo), _n(texto)])
    if inf['alta'] is not None:
        texto = f'{M.br(inf["alta"], 2)} mL/h ({inf["alta_pct"]}% acima da basal)'
        if inf['horas_alta']:
            texto += f', por cerca de {inf["horas_alta"]} h/dia'
        linhas8.append([_m('Taxa alta'), _n(texto)])
    if inf['extra_ml']:
        linhas8.append([_m('Dose extra'), _n(f'{M.br(M.D(inf["extra_ml"]), 2)} mL (≈ {M.br(inf["extra_mg"])} mg de '
                                             'levodopa), no máximo uma por hora')])
    if inf['ataque_ml'] is not None:
        linhas8.append([_m('Dose de ataque'), _n(f'{M.br(inf["ataque_ml"], 1)} mL (≈ {inf["ataque_mg"]} mg de '
                                                 'levodopa), no início e após interrupção de mais de 3 horas')])
    n = inf['frascos_dia']
    linhas8.append([_m('Consumo previsto'), _n(f'{n} frasco{"s" if n > 1 else ""} por dia — {n * 30} frascos por mês '
                                               f'(caixa com 7 frascos; {inf["caixas_mes"]} caixas por mês)')])
    if cli.get('local_inicio'):
        linhas8.append([_m('Local de início'), _n(cli['local_inicio'])])
    else:
        pendencias.append('local de início (item 8)')
        linhas8.append([_m('Local de início'), _c('[A DEFINIR]')])
    linhas8.append([_m('Duração'), _n('Uso contínuo, por tempo indeterminado')])
    els[i8][1] = reconstruir_tabela(els[i8][1], 0, linhas8)

    i8n = achar('Taxas iniciais estimadas')
    formula = ('[(EL × 0,92 × 1,41) ÷ 240] ÷ horas de vigília' if inf['conversao'] == '1' else
               f'aplicada a {inf["conversao"]} do EL, [(EL × {inf["conversao"]} × 0,92 × 1,41) ÷ 240] ÷ horas de '
               'vigília (conversão reduzida, escolha clínica fora da bula)')
    composicao = []
    if inf['horas_alta']:
        composicao.append('as horas na taxa alta')
    if inf['horas_baixa']:
        composicao.append('as horas na taxa baixa')
    if inf['extras_dia']:
        composicao.append('as doses extras previstas')
    inclui = f', considerando {" e ".join(composicao)}' if composicao else ''
    nota = (f'Taxas iniciais estimadas a partir da dose equivalente de levodopa pela fórmula da bula, {formula}, e '
            'individualizadas depois na titulação. A seringa preparada a partir do frasco vale 24 horas e o volume não '
            f'utilizado é descartado; com volume previsto de cerca de {M.br(M.q(inf["volume_dia"], "0.1"), 1)} mL por '
            f'dia{inclui}, o consumo é de {n} frasco{"s" if n > 1 else ""} por dia.')
    els[i8n][1] = reescrever_paragrafo(els[i8n][1], _n(nota))

    # --- 11. ADI 7265 ---
    i11 = achar('Requisito (ADI 7265)', 'w:tbl')
    trs = linhas_da_tabela(els[i11][1])
    t11 = els[i11][1]
    data_ans = rel.get('data_consulta_ans')
    linha2 = [None, [('sem negativa de incorporação nem proposta de atualização do Rol em análise localizada em '
                      'consulta ao site da ANS em ', NORMAL)] + (_n(data_ans) if data_ans else _c('[dd/mm/aaaa]'))]
    if not data_ans:
        pendencias.append('data da consulta ao site da ANS (item 11) — conferir no dia')
    qualificacao = med.get('qualificacao') or PADRAO['qualificacao_adi']
    crm_seg = [(f'{qualificacao}, CRM/', NORMAL)] + (_n(uf) if uf else _c('[UF]')) + [(' ', NORMAL)]
    crm_seg += _n(str(crm)) if crm else _c('[CRM]')
    crm_seg += [(', RQE ', NORMAL)] + (_n(str(rqe)) if rqe else _c('[RQE]')) + [(' — exigência também da bula', NORMAL)]
    if not crm:
        pendencias.append('CRM')
    if not rqe:
        pendencias.append('RQE')
    t11 = t11[:trs[2].start()] + preencher_linha(trs[2].group(0), linha2) + t11[trs[2].end():]
    t11 = t11[:trs[1].start()] + preencher_linha(trs[1].group(0), [None, crm_seg]) + t11[trs[1].end():]
    els[i11][1] = t11

    # --- 13. conclusão e assinatura ---
    i13 = achar('Pelo exposto, atesto')
    segs13 = [('Pelo exposto, atesto que o paciente ', NORMAL), (nome_paciente, CAMPO),
              (' é portador de doença de Parkinson avançada, com flutuações motoras e discinesias incapacitantes, '
               'refratárias ao tratamento medicamentoso otimizado, tendo sido esgotadas as alternativas farmacológicas e '
               'consideradas inadequadas as alternativas com cobertura no Rol da ANS. Nessas condições, a '
               'foslevodopa/foscarbidopa (Vyalev®) é indispensável para o controle do quadro e para a qualidade de vida '
               'do paciente.', NORMAL)]
    els[i13][1] = reescrever_paragrafo(els[i13][1], [(flexionar(t, sexo), k) for t, k in segs13])

    i_local = achar('São Paulo, ')
    cidade = med.get('cidade')
    els[i_local][1] = reescrever_paragrafo(els[i_local][1], (_n(cidade) if cidade else _c('[Cidade]'))
                                           + [(', ', NORMAL), (data_rel, NORMAL)])
    i_nome = achar('Nome do Médico')
    els[i_nome][1] = reescrever_paragrafo(els[i_nome][1], [(nome_medico, NEGRITO)] if nome_medico else _c('[Nome do médico]'))
    i_tit = i_nome + 1
    titulo = med.get('titulo_assinatura') or PADRAO['titulo_assinatura']
    segs_tit = [(f'{titulo} · CRM/', MANTER)] + (_n(uf) if uf else _c('[UF]')) + [(' ', NORMAL)]
    segs_tit += (_n(str(crm)) if crm else _c('[CRM]')) + [('  RQE ', NORMAL)] + (_n(str(rqe)) if rqe else _c('[RQE]'))
    els[i_tit][1] = reescrever_paragrafo(els[i_tit][1], segs_tit)
    i_cli = i_tit + 1
    segs_cli = (_n(med['clinica']) if med.get('clinica') else _c('[Clínica]')) + [(' — ', NORMAL)]
    segs_cli += (_n(med['endereco']) if med.get('endereco') else _c('[Endereço]'))
    if cidade:
        segs_cli += [(f', {cidade}', NORMAL)]
    els[i_cli][1] = reescrever_paragrafo(els[i_cli][1], segs_cli)
    for chave, rotulo in (('nome', 'nome do médico'), ('cidade', 'cidade'), ('clinica', 'clínica'),
                          ('endereco', 'endereço da clínica')):
        if not med.get(chave):
            pendencias.append(rotulo)

    # --- gênero nos trechos fixos ---
    for el in els:
        el[1] = flexionar_xml(el[1], sexo)

    novo_corpo = ''.join(x for _t, x in els)
    novo_doc = doc[:abre] + novo_corpo + doc[fecha:]
    partes['word/document.xml'] = novo_doc.encode('utf-8')
    # O relatório é de quem o gera: as propriedades do arquivo não levam o autor do modelo.
    if 'docProps/core.xml' in partes:
        core = partes['docProps/core.xml'].decode('utf-8')
        core = re.sub(r'<cp:lastModifiedBy>.*?</cp:lastModifiedBy>', '<cp:lastModifiedBy></cp:lastModifiedBy>', core)
        core = re.sub(r'<dc:creator>.*?</dc:creator>', '<dc:creator></dc:creator>', core)
        partes['docProps/core.xml'] = core.encode('utf-8')
    with zipfile.ZipFile(modelo) as z_in, zipfile.ZipFile(saida, 'w', zipfile.ZIP_DEFLATED) as z_out:
        for info in z_in.infolist():
            z_out.writestr(info, partes[info.filename])
    # Pendências sem repetição, na ordem em que apareceram.
    vistas, unicas = set(), []
    for p in pendencias:
        if p.lower() not in vistas:
            vistas.add(p.lower())
            unicas.append(p)
    return {'saida': saida, 'pendencias': unicas, 'calculo': calc}
