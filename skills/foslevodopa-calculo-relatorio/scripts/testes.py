"""Autoteste: `python foslevodopa.py testar`. Contas feitas à mão, cada uma com a origem."""
import json
import re
import shutil
import subprocess
import tempfile
import zipfile
from decimal import Decimal
from pathlib import Path

import motor as M
import reconhecer as R
import tabelas as T

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
falhas = []
total = [0]


def confere(cond, msg):
    total[0] += 1
    if not cond:
        falhas.append(msg)


def ig(a, b, msg):
    confere(Decimal(str(a)) == Decimal(str(b)), f'{msg}: esperado {b}, veio {a}')


def caso(meds, inf=None, opcoes=None):
    return {'medicamentos': meds, 'infusao': inf or {}, 'opcoes': opcoes or {}}


def L(codigo, mg, t, periodo='vigilia', **kw):
    return dict(codigo=codigo, mg_por_tomada=mg, tomadas_dia=t, periodo=periodo, **kw)


def secao_infusao():
    # O exemplo do próprio modelo do relatório: EL 875 mg, vigília 18 h, baixa 30 %, alta 10 %.
    r = M.calcular_infusao(caso([], {'el': 875, 'horas_vigilia': 18, 'baixa_pct': 30, 'alta_pct': 10,
                                     'extra_ml': '0.20', 'ataque_ml': '0.6'}))
    ig(r['basal'], '0.26', 'modelo: basal'); ig(r['baixa'], '0.18', 'modelo: baixa'); ig(r['alta'], '0.29', 'modelo: alta')
    ig(r['frascos_dia'], 1, 'modelo: frascos'); ig(r['ataque_mg'], 100, 'modelo: ataque ≈ 100 mg (Tabela 6)')
    ig(T.TABELA_7[r['extra_ml']], 34, 'modelo: extra ≈ 34 mg')
    # Frascos (24 h, frasco de 10 mL; guia, Tabela 1).
    for el, basal, frascos in ((1000, '0.34', 1), (1700, '0.57', 2), (1300, '0.44', 2), (3100, '1.05', 3)):
        r = M.calcular_infusao(caso([], {'el': el}))
        ig(r['basal'], basal, f'EL {el}/16 h: basal'); ig(r['frascos_dia'], frascos, f'EL {el}/16 h: frascos')
    r = M.calcular_infusao(caso([], {'el': 3100}))
    confere(any('1,04' in a for a in r['avisos']), 'EL 3.100: aviso de 1,04 mL/h')
    confere(any('25 mL' in a for a in r['avisos']), 'EL 3.100: aviso de 25 mL/dia')
    # A noite na taxa baixa reduz os frascos: 0,44×16 + 0,31×8 = 9,52 mL → 1.
    r = M.calcular_infusao(caso([], {'el': 1300, 'baixa_pct': 30, 'horas_baixa': 8}))
    ig(r['baixa'], '0.31', 'EL 1.300: baixa'); ig(r['volume_dia'], '9.52', 'EL 1.300: volume'); ig(r['frascos_dia'], 1, 'EL 1.300: frascos com a noite na baixa')
    # Vigília diferente de 16 h e conversão reduzida.
    r = M.calcular_infusao(caso([], {'el': 1200, 'horas_vigilia': 12}))
    ig(r['el16'], 1600, 'EL16 com 12 h'); ig(r['basal'], '0.54', 'basal com 12 h')   # 1200·1,2972/240/12 = 0,5405
    r = M.calcular_infusao(caso([], {'el': 1500, 'conversao': '2/3'}))
    ig(r['basal'], '0.34', 'conversão 2/3')   # 1000·1,2972/3840 = 0,3378
    confere(any('fora' in a or 'não está na bula' in a for a in r['avisos']), 'conversão reduzida avisa')
    # Tabela 5: a fórmula cai na faixa impressa em cada uma das 28 faixas (16 h).
    for inicio, fim, tmin, tmax, _f in T.tabela_5():
        meio = 350 if inicio is None else (3200 if fim is None else inicio + 50)
        r = M.calcular_infusao(caso([], {'el': meio}))
        dentro = Decimal(str(tmin)) - Decimal('0.01') <= r['basal'] <= Decimal(str(tmax)) + Decimal('0.01')
        if inicio is not None and fim is None:
            dentro = r['basal'] >= Decimal('1.04')
        if inicio is None:
            dentro = r['basal'] <= Decimal('0.16')
        confere(dentro, f'Tabela 5, EL16 {meio}: basal {r["basal"]} fora de {tmin}–{tmax}')
    # Recusas.
    for inf, trecho in (({'el': 1000, 'extra_ml': '0.12'}, 'Tabela 7'), ({'el': 1000, 'ataque_ml': '3.5'}, '3,0'),
                        ({'el': 1000, 'horas_vigilia': 7}, 'vigília'), ({'el': 1000, 'baixa_pct': 40}, 'baixa'),
                        ({'el': 1000, 'baixa_pct': 20, 'horas_baixa': 16, 'alta_pct': 5, 'horas_alta': 10}, '24')):
        try:
            M.calcular_infusao(caso([], inf))
            confere(False, f'deveria recusar {inf}')
        except M.EntradaInvalida as exc:
            confere(trecho in str(exc), f'recusa de {inf} sem "{trecho}": {exc}')


def secao_ledd():
    # Jost, Tabela 3: opicapona 50 mg + levodopa 150 mg 4x = 600 + 300 = 900.
    r = M.calcular_ledd(caso([L('levodopa_li', 150, 4), L('opicapona', 50, 1)]))
    ig(r['ledd_total'], 900, 'Jost: opicapona'); ig(r['el_bula'], '798.00', 'bula: opicapona ×1,33')
    r = M.calcular_ledd(caso([L('levodopa_li', 150, 4), L('opicapona', 50, 1)], opcoes={'opicapona_fator_pratica': True}))
    ig(r['el_bula'], 900, 'prática: opicapona ×1,5')
    confere(any('1,5' in a for a in r['avisos']), 'opicapona ×1,5 avisa')
    # Jost: istradefilina 20 mg + levodopa 100 mg 3x = 300 + 60 = 360.
    r = M.calcular_ledd(caso([L('levodopa_li', 100, 3), L('istradefilina', 20, 1)]))
    ig(r['ledd_total'], 360, 'Jost: istradefilina')
    # Jost: foslevodopa 0,6 mL + 0,3 mL/h × 16 h = 1.296 mg/dia → 972.
    r = M.calcular_ledd(caso([L('foslevodopa_sc', 1296, 1)]))
    ig(r['ledd_total'], 972, 'Jost: foslevodopa'); ig(r['el_bula'], 0, 'foslevodopa fora do EL')
    # Stalevo 150 4x + Prolopa HBS 100 noturna: LEDD 600 + 75 + 0,33×600; EL 600×1,33.
    r = M.calcular_ledd(caso([L('levodopa_entacapona', 150, 4), L('levodopa_lc', 100, 1, 'noturna')]))
    ig(r['ledd_total'], '873.00', 'Stalevo + HBS noturna'); ig(r['el_bula'], '798.00', 'Stalevo: EL')
    # Esquema misto: Prolopa 200 4x + entacapona 4x + pramipexol 1 mg 3x + rasagilina 1 mg + amantadina 100 2x.
    meds = [L('levodopa_li', 200, 4), L('entacapona', 200, 4), L('pramipexol', 1, 3), L('rasagilina', 1, 1),
            L('amantadina', 100, 2)]
    r = M.calcular_ledd(caso(meds))
    ig(r['ledd_total'], '1664.00', 'esquema misto'); ig(r['el_bula'], '1064.00', 'esquema misto: EL')
    meds[0]['tomadas_com_comt'] = 2
    ig(M.calcular_ledd(caso(meds))['ledd_comt'], '132.00', 'entacapona em 2 de 4 tomadas')
    # Entacapona 5x com Prolopa 5x na vigília + HBS noturna: a noturna fica de fora (sem dose de entacapona sobrando).
    r = M.calcular_ledd(caso([L('levodopa_li', 200, 5), L('levodopa_lc', 100, 1, 'noturna'), L('entacapona', 200, 5)]))
    ig(r['ledd_comt'], '330.00', 'entacapona não cobre a noturna sem dose sobrando')
    r = M.calcular_ledd(caso([L('levodopa_li', 200, 5), L('levodopa_lc', 100, 1, 'noturna'), L('entacapona', 200, 6)]))
    ig(r['ledd_comt'], '354.75', 'entacapona com a 6ª dose cobre a noturna')
    r = M.calcular_ledd(caso([L('levodopa_li', 100, 4), L('levodopa_li', 100, 1, 'resgate'), L('entacapona', 200, 8)]))
    ig(r['ledd_comt'], '132.00', 'resgate nunca coberto por padrão')
    # Resgate e noturna: na LEDD, fora do EL.
    r = M.calcular_ledd(caso([L('levodopa_li', 100, 4), L('levodopa_li', 100, 1, 'resgate'),
                              L('levodopa_lc', 200, 1, 'noturna')]))
    ig(r['ledd_total'], 650, 'resgate e noturna na LEDD'); ig(r['el_bula'], 400, 'resgate e noturna fora do EL')
    # Safinamida fixa, zonisamida e anticolinérgico.
    ig(M.calcular_ledd(caso([L('levodopa_li', 100, 3), L('safinamida', 100, 1)]))['ledd_total'], 450, 'safinamida 150 fixo')
    r = M.calcular_ledd(caso([L('levodopa_li', 100, 3), L('safinamida', 75, 1)]))
    confere(any('Safinamida' in a for a in r['avisos']), 'safinamida fora de 50/100 avisa')
    ig(M.calcular_ledd(caso([L('levodopa_li', 100, 3), L('zonisamida', 25, 1)]))['ledd_total'], 300, 'zonisamida não soma')
    ig(M.calcular_ledd(caso([L('levodopa_li', 100, 3), dict(L('anticolinergico', 2, 2), eficaz_updrs=True)]))['ledd_total'],
       500, 'anticolinérgico eficaz')
    ig(M.calcular_ledd(caso([L('levodopa_li', 100, 3), L('anticolinergico', 2, 2)]))['ledd_total'], 300,
       'anticolinérgico sem eficácia documentada')
    ig(M.calcular_ledd(caso([L('levodopa_li', 100, 1), L('rotigotina', 4, 1)]))['ledd_total'], 220, 'rotigotina')
    ig(M.calcular_ledd(caso([L('levodopa_er', 95, 2)]))['ledd_total'], '95.0', 'Jost: IPX066 ×0,5')
    # Recusas.
    for meds, trecho in (([L('levodopa_entacapona', 100, 3), L('tolcapona', 100, 3)], 'COMT'),
                         ([L('xpto', 100, 3)], 'desconhecido'), ([L('levodopa_li', -1, 3)], 'mg'),
                         ([L('levodopa_li', 100, 0)], 'tomadas'), ([], 'Nenhum')):
        try:
            M.calcular_ledd(caso(meds))
            confere(False, f'deveria recusar {meds}')
        except M.EntradaInvalida as exc:
            confere(trecho in str(exc), f'recusa sem "{trecho}": {exc}')


def secao_reconhecer():
    casos = [
        ('Prolopa 250 1 cp 8/8h', 'levodopa_li', 200, 3, 'vigilia'),
        ('Prolopa HBS 125 1 cp ao deitar', 'levodopa_lc', 100, 1, 'noturna'),
        ('Parkidopa 250/25 3/4 cp 5x/dia', 'levodopa_li', 187.5, 5, 'vigilia'),
        ('Stalevo 150/37,5/200 1 cp às 7h, 11h, 15h e 19h', 'levodopa_entacapona', 150, 4, 'vigilia'),
        ('Sifrol ER 0,75 mg 1x/dia', 'pramipexol', 0.75, 1, None),
        ('Neupro 4 mg/24h', 'rotigotina', 4, 1, None),
        ('Ongentys 50 mg ao deitar', 'opicapona', 50, 1, None),
        ('Prolopa BD 100/25 1/2 cp 6/6h', 'levodopa_li', 50, 4, 'vigilia'),
        ('Mantidan 100 mg 2 vezes ao dia', 'amantadina', 100, 2, None),
        ('Prolopa 125 SOS', 'levodopa_li', 100, None, 'resgate'),
    ]
    for texto, codigo, mg, tomadas, periodo in casos:
        r = R.reconhecer_linha(texto)
        confere(r['codigo'] == codigo, f'reconhecer "{texto}": código {r["codigo"]}')
        confere(r['mg_por_tomada'] == mg, f'reconhecer "{texto}": mg {r["mg_por_tomada"]}')
        confere(r['tomadas_dia'] == tomadas, f'reconhecer "{texto}": tomadas {r["tomadas_dia"]}')
        confere(r['periodo'] == periodo, f'reconhecer "{texto}": período {r["periodo"]}')
        confere(r['conferido'] is False, 'sugestão nasce sem conferir')
    confere(R.reconhecer_linha('Losartana 50 mg 1x/dia')['codigo'] is None, 'não antiparkinsoniano fica de fora')
    confere(R.reconhecer_linha('Parkidopa 250/25 3/4 cp 5x/dia').get('dose_tomada_texto') == '3/4 comp', 'texto da dose')


def secao_privacidade():
    import foslevodopa as F
    confere(F.checar_privacidade({'paciente': {'nome': 'Fulano'}}), 'nome do paciente é barrado')
    confere(F.checar_privacidade({'clinico': {'quadro_atual': 'CPF 123.456.789-09'}}), 'CPF é barrado')
    confere(F.checar_privacidade({'paciente': {'sexo': 'F'}, 'clinico': {'quadro_atual': 'nasceu em 01/02/1950'}}),
            'data de nascimento é barrada')
    confere(not F.checar_privacidade({'paciente': {'sexo': 'F', 'ano_diagnostico': 2019}, 'medico': {'nome': 'Dra. X',
            'email': 'x@y.com'}}), 'dados do próprio médico são permitidos')


def secao_relatorio():
    import foslevodopa as F
    import relatorio as REL
    base = json.loads(json.dumps(F.EXEMPLO))
    base['paciente']['sexo'] = 'F'
    base['medico'] = {'nome': 'Dra. Teste', 'crm': '000000', 'uf': 'SP', 'rqe': '00000', 'cidade': 'São Paulo',
                      'clinica': 'Clínica Exemplo', 'endereco': 'Rua Exemplo, 1'}
    base['clinico']['local_inicio'] = 'Hospital Exemplo'
    base['relatorio'] = {'data': '18/12/2026', 'data_consulta_ans': '17/12/2026'}
    with tempfile.TemporaryDirectory() as tmp:
        saida = Path(tmp) / 'r.docx'
        res = REL.gerar(base, str(RAIZ / 'assets' / 'modelo-relatorio-vyalev.docx'), str(saida))
        with zipfile.ZipFile(saida) as z:
            xml = z.read('word/document.xml').decode('utf-8')
            core = z.read('docProps/core.xml').decode('utf-8')
        confere('Freua' not in core, 'propriedades do arquivo sem o autor do modelo')
        import xml.dom.minidom as mini
        mini.parseString(xml.encode('utf-8'))
        texto = ''.join(re.findall(r'<w:t(?:\s[^>]*)?>([^<]*)</w:t>', xml))
        confere('A paciente [Nome da paciente], portadora' in texto, 'feminino no item 1')
        confere(not re.search(r'\bo paciente\b|\bportador\b', texto), 'nenhum masculino sobrando no feminino')
        confere('Dra. Teste' in texto and 'CRM/SP 000000' in texto, 'dados do médico na assinatura')
        confere('Hospital Exemplo' in texto, 'local de início')
        confere(res['pendencias'] == ['nome do paciente (cabeçalho, item 1 e item 13)', 'resultado de cada alternativa (item 4.2)'],
                f'pendências: {res["pendencias"]}')
        confere('Ensaio clínico randomizado de fase 3.' in texto and 'NCT04380142' in texto, 'item 9 intacto')
        confere(texto.count('[Nome da paciente]') == 3, 'nome da paciente a preencher em 3 lugares')
        destaques = re.findall(r'<w:highlight w:val="yellow" />', xml)
        confere(len(destaques) >= 3, 'campos em amarelo')


def secao_painel():
    """O painel calcula igual ao script (Node.js, se houver)."""
    node = shutil.which('node')
    if not node:
        print('  (painel: Node.js ausente — comparação pulada)')
        return
    html = (RAIZ / 'assets' / 'painel.html').read_text(encoding='utf-8')
    motor_js = re.search(r'<script id="motor">(.*?)</script>', html, flags=re.S).group(1)
    casos = [
        caso([L('levodopa_li', 187.5, 5), L('pramipexol', 0.75, 1), L('amantadina', 200, 1)],
             {'horas_vigilia': 18, 'baixa_pct': 30, 'horas_baixa': 6, 'alta_pct': 10, 'extra_ml': '0.20', 'extras_dia': 2}),
        caso([L('levodopa_entacapona', 150, 4), L('levodopa_lc', 100, 1, 'noturna')], {'horas_vigilia': 16}),
        caso([L('levodopa_li', 200, 6), L('opicapona', 50, 1), L('safinamida', 100, 1)],
             {'horas_vigilia': 17, 'conversao': '2/3', 'alta_pct': 5, 'horas_alta': 4}, {'opicapona_fator_pratica': True}),
        caso([L('levodopa_li', 250, 8), L('entacapona', 200, 8), L('istradefilina', 20, 1)], {'horas_vigilia': 15}),
        caso([L('levodopa_li', 200, 5), L('levodopa_lc', 100, 1, 'noturna'), L('entacapona', 200, 5)], {}),
        caso([L('levodopa_li', 100, 4), L('levodopa_lc', 200, 1, 'noturna'), L('tolcapona', 100, 3)], {}),
    ]
    for el in range(300, 3300, 37):
        casos.append(caso([L('levodopa_li', el, 1)], {'horas_vigilia': 16, 'baixa_pct': 25, 'horas_baixa': 8}))
    dados = json.dumps({'T': T.dados_para_painel(), 'casos': casos}, default=str)
    with tempfile.TemporaryDirectory() as tmp:
        arq = Path(tmp) / 't.js'
        arq.write_text(motor_js + '\nconst D = ' + dados + ';\nconsole.log(JSON.stringify(D.casos.map(c => {'
                       'const l = calcularLEDD(c, D.T); const i = calcularInfusao(c, l, D.T);'
                       'return [l.ledd_total, l.el_bula, i.basal, i.baixa, i.alta, i.volume, i.frascos]; })));',
                       encoding='utf-8')
        js = json.loads(subprocess.run([node, str(arq)], capture_output=True, text=True, check=True).stdout)
    for c, (ledd, el, basal, baixa, alta, vol, fr) in zip(casos, js):
        L_ = M.calcular_ledd(c)
        I_ = M.calcular_infusao(c, L_)
        par = [(float(L_['ledd_total']), ledd, 'LEDD'), (float(L_['el_bula']), el, 'EL'), (float(I_['basal']), basal, 'basal'),
               (float(I_['baixa']) if I_['baixa'] is not None else None, baixa, 'baixa'),
               (float(I_['alta']) if I_['alta'] is not None else None, alta, 'alta'),
               (float(I_['volume_dia']), vol, 'volume'), (I_['frascos_dia'], fr, 'frascos')]
        for py, jsv, nome in par:
            igual = (py is None and jsv is None) or (py is not None and jsv is not None and abs(py - jsv) < 0.006)
            confere(igual, f'painel × script ({nome}): {py} × {jsv} em {c["medicamentos"][0]}')


def rodar(verbose=False):
    for nome, fn in (('infusão', secao_infusao), ('LEDD', secao_ledd), ('reconhecer', secao_reconhecer),
                     ('privacidade', secao_privacidade), ('relatório', secao_relatorio), ('painel', secao_painel)):
        antes = len(falhas)
        fn()
        print(f'{"OK " if len(falhas) == antes else "FALHOU"} {nome}')
    print(f'\n{total[0] - len(falhas)}/{total[0]} verificações.')
    for f in falhas:
        print(' -', f)
    return 1 if falhas else 0
