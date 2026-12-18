"""Motor de cálculo: LEDD (Jost 2023), EL da bula (Tabela 4) e infusão de VYALEV®.

Determinístico, sem IA e sem rede. Tudo em Decimal, com arredondamento de meio
para cima a 0,01 mL/h — o passo da bomba ("incrementos de 0,01 mL/h", bula).

Duas grandezas que não se confundem:
- LEDD (Jost 2023): toda a carga dopaminérgica do dia — levodopa de qualquer
  período, inibidores da COMT, agonistas, IMAO-B, amantadina… Serve para
  acompanhar e comparar.
- EL da bula (Tabela 4): só a levodopa oral tomada NA VIGÍLIA (×1 imediata,
  ×0,75 controlada), somada, e depois o fator do inibidor da COMT. É o que
  entra na conversão para a infusão. Usar a LEDD daria infusão maior que a
  da bula.

Nada aqui prescreve: o resultado é apoio ao cálculo, e a prescrição, o início
em ambiente médico e a titulação são do médico (bula, item 8).
"""
import math
from decimal import ROUND_HALF_UP, Decimal

import tabelas as T

MEDS = {m['codigo']: m for m in T.MEDICAMENTOS}
PERIODOS = ('vigilia', 'noturna', 'resgate')


class EntradaInvalida(ValueError):
    """Erro de preenchimento, com mensagem em português para o médico."""


def D(valor):
    return Decimal(str(valor))


def q(valor, casas='0.01'):
    return D(valor).quantize(Decimal(casas), rounding=ROUND_HALF_UP)


def br(valor, casas=None):
    """Número no formato brasileiro: 1.234,5 — sem zeros sobrando se casas=None."""
    valor = D(valor)
    if casas is None:
        texto = format(valor.normalize(), 'f')
        if '.' in texto:
            texto = texto.rstrip('0').rstrip('.')
    else:
        texto = f'{valor:.{casas}f}'
    inteiro, _, frac = texto.partition('.')
    negativo = inteiro.startswith('-')
    inteiro = inteiro.lstrip('-')
    grupos = []
    while len(inteiro) > 3:
        grupos.insert(0, inteiro[-3:])
        inteiro = inteiro[:-3]
    grupos.insert(0, inteiro)
    saida = '.'.join(grupos) + (',' + frac if frac else '')
    return ('-' if negativo else '') + saida


def mg_int(valor):
    return int(q(valor, '1'))


# ---------------------------------------------------------------------------
# LEDD e EL da bula
# ---------------------------------------------------------------------------

def _linha_valida(i, linha):
    codigo = (linha.get('codigo') or '').strip()
    med = MEDS.get(codigo)
    if med is None:
        raise EntradaInvalida(f'Linha {i}: medicamento "{codigo}" desconhecido. Use um código de `medicamentos`.')
    try:
        mg = D(linha.get('mg_por_tomada'))
        tomadas = D(linha.get('tomadas_dia', 1))
    except Exception:
        raise EntradaInvalida(f'Linha {i} ({med["nome"]}): mg por tomada e tomadas por dia precisam ser números.') from None
    if not mg.is_finite() or mg <= 0 or mg > 10000:
        raise EntradaInvalida(f'Linha {i} ({med["nome"]}): mg por tomada fora do esperado ({linha.get("mg_por_tomada")}).')
    if tomadas != tomadas.to_integral_value() or not 1 <= tomadas <= 24:
        raise EntradaInvalida(f'Linha {i} ({med["nome"]}): tomadas por dia deve ser inteiro de 1 a 24.')
    periodo = (linha.get('periodo') or 'vigilia').strip()
    if med['classe'] == 'levodopa' and periodo not in PERIODOS:
        raise EntradaInvalida(f'Linha {i}: período "{periodo}" desconhecido (vigilia, noturna ou resgate).')
    com_comt = linha.get('tomadas_com_comt')
    if com_comt is not None:
        com_comt = D(com_comt)
        if com_comt != com_comt.to_integral_value() or not 0 <= com_comt <= tomadas:
            raise EntradaInvalida(f'Linha {i}: tomadas com o inibidor da COMT vai de 0 a {int(tomadas)}.')
    return med, mg, tomadas, periodo, com_comt


def _cobertura_padrao(lidas, comt, inibidores):
    """Tomadas de cada levodopa cobertas pela entacapona/tolcapona separadas, sem `tomadas_com_comt`.

    Jost (nota a): a entacapona vale ~4 h e a tolcapona ~8 h depois da tomada, e só
    as doses de levodopa nessa janela ganham o acréscimo. Sem a informação, o padrão
    é o esquema habitual: o inibidor acompanha as doses da vigília; as noturnas só
    entram se sobrarem doses dele; o resgate nunca entra por padrão.
    """
    cobertura = {}
    if comt not in inibidores or comt == 'opicapona':
        return cobertura
    doses = sum((tomadas for (med, _mg, tomadas, _p, _c), _l in lidas if med['codigo'] == comt), Decimal(0))
    if comt == 'tolcapona':
        doses = Decimal(99)   # ~8 h por dose: na prática cobre vigília e noite
    for periodo in ('vigilia', 'noturna'):
        for (med, _mg, tomadas, per, _c), linha in lidas:
            if med['classe'] == 'levodopa' and not med.get('comt_embutido') and per == periodo:
                usar = min(tomadas, doses)
                cobertura[id(linha)] = usar
                doses -= usar
    for (med, *_r), linha in lidas:
        cobertura.setdefault(id(linha), Decimal(0))
    return cobertura


def calcular_ledd(caso):
    """LEDD (Jost 2023) e EL da bula a partir de `caso['medicamentos']`."""
    linhas = caso.get('medicamentos') or []
    if not linhas:
        raise EntradaInvalida('Nenhum medicamento informado.')
    if len(linhas) > 30:
        raise EntradaInvalida('Mais de 30 linhas de medicamento: confira a lista.')
    opicapona_pratica = bool((caso.get('opcoes') or {}).get('opicapona_fator_pratica'))

    lidas = [(_linha_valida(i, l), l) for i, l in enumerate(linhas, 1)]
    inibidores = {med['codigo'] for (med, *_), _l in lidas if med['classe'] == 'comt'}
    embutido = {med.get('comt_embutido') for (med, *_), _l in lidas if med.get('comt_embutido')}
    todos_comt = inibidores | embutido
    if len(todos_comt) > 1:
        raise EntradaInvalida('Dois inibidores da COMT diferentes ao mesmo tempo: não há fator para a combinação '
                              f'({", ".join(sorted(todos_comt))}). Confira a lista.')
    comt = next(iter(todos_comt), None)
    cobertura = _cobertura_padrao(lidas, comt, inibidores)

    avisos, detalhe = [], []
    led_levodopa = Decimal(0)
    base_comt = Decimal(0)          # LEDD da levodopa das tomadas cobertas pelo inibidor
    outros = Decimal(0)
    el_vigilia = Decimal(0)
    tomadas_vigilia = 0
    istradefilina = []
    for (med, mg, tomadas, periodo, com_comt), linha in lidas:
        mg_dia = mg * tomadas
        item = {'codigo': med['codigo'], 'nome': med['nome'], 'descricao': linha.get('descricao') or med['nome'],
                'mg_por_tomada': mg, 'tomadas_dia': int(tomadas), 'mg_dia': mg_dia,
                'periodo': periodo if med['classe'] == 'levodopa' else '', 'ledd': Decimal(0), 'el': Decimal(0),
                'nota': ''}
        classe = med['classe']
        if classe == 'levodopa':
            parcela = mg_dia * D(med['fator'])
            led_levodopa += parcela
            item['ledd'] = parcela
            # Tomadas cobertas pelo inibidor da COMT: Stalevo cobre as próprias;
            # opicapona cobre o dia inteiro (Jost, nota a); entacapona/tolcapona
            # separadas cobrem o que o médico disser (padrão: todas).
            if med.get('comt_embutido'):
                cobertas = tomadas
            elif comt == 'opicapona':
                cobertas = tomadas
            elif comt in inibidores:
                cobertas = com_comt if com_comt is not None else cobertura[id(linha)]
            else:
                cobertas = Decimal(0)
            base_comt += mg * cobertas * D(med['fator'])
            if periodo == 'vigilia':
                if med['formulacao_bula'] is None:
                    item['nota'] = 'fora do EL da bula (não é levodopa oral de uso contínuo na vigília)'
                else:
                    el = mg_dia * D(med['formulacao_bula'])
                    el_vigilia += el
                    item['el'] = el
                    tomadas_vigilia += int(tomadas)
                    if med['codigo'] == 'levodopa_dupla':
                        avisos.append('Levodopa de dupla liberação: a Tabela 4 da bula não a cita; no EL foi usado '
                                      '0,75 (liberação controlada). Confira.')
            else:
                item['nota'] = f'fora do EL da bula (dose {"noturna" if periodo == "noturna" else "de resgate"})'
        elif classe == 'comt':
            item['nota'] = 'inibidor da COMT (soma fração da LEDD da levodopa)'
        elif classe == 'istradefilina':
            istradefilina.append(item)
        elif classe == 'anticolinergico':
            if linha.get('eficaz_updrs'):
                item['ledd'] = D(100) * tomadas
                item['nota'] = '100 mg por dose eficaz (Jost, nota c)'
                outros += item['ledd']
            else:
                item['nota'] = 'não soma: só conta a dose que melhora o UPDRS-III em ≥ 5 pontos (Jost, nota c)'
        elif classe == 'zonisamida':
            item['nota'] = 'não soma: Jost diz que a conversão não deve ser usada fora do Japão'
        elif med.get('fixo') is not None:
            item['ledd'] = D(med['fixo'])
            outros += item['ledd']
            if med['codigo'] == 'safinamida' and mg_dia not in (D(50), D(100)):
                avisos.append(f'Safinamida {br(mg_dia)} mg/dia: Jost propõe 150 mg de LEDD para 50 ou 100 mg/dia; '
                              'foi usado 150 mg.')
        else:
            item['ledd'] = mg_dia * D(med['fator'])
            outros += item['ledd']
        detalhe.append(item)

    led_comt = Decimal(0)
    if comt:
        led_comt = base_comt * D(MEDS[comt]['fator'])
        if led_levodopa == 0:
            avisos.append('Inibidor da COMT sem levodopa: ele não soma nada à LEDD.')
    for item in istradefilina:
        item['ledd'] = D('0.2') * (led_levodopa + led_comt)
        item['nota'] = '0,2 × (LEDD da levodopa + da COMT) (Jost, nota d)'
        outros += item['ledd']

    fator_el = Decimal(1)
    if comt:
        fator_el = D(T.FATOR_COMT_BULA)
        if comt == 'opicapona' and opicapona_pratica:
            fator_el = D(T.FATOR_OPICAPONA_PRATICA)
            avisos.append('EL com ×1,5 para a opicapona, por escolha clínica: a bula traz ×1,33 para qualquer '
                          'inibidor da COMT, em qualquer dose.')
    el = el_vigilia * fator_el
    ledd = led_levodopa + led_comt + outros
    if el_vigilia == 0:
        avisos.append('Nenhuma levodopa oral na vigília: o EL da bula é zero e a infusão não pode ser estimada.')
    return {
        'linhas': detalhe,
        'ledd_total': ledd, 'ledd_levodopa': led_levodopa, 'ledd_comt': led_comt, 'ledd_outros': outros,
        'comt': comt, 'comt_nome': MEDS[comt]['nome'] if comt else '',
        'el_vigilia_sem_comt': el_vigilia, 'fator_el': fator_el, 'el_bula': el,
        'tomadas_levodopa_vigilia': tomadas_vigilia,
        'avisos': avisos,
    }


# ---------------------------------------------------------------------------
# Infusão de VYALEV®
# ---------------------------------------------------------------------------

def faixa_tabela_5(el16):
    for inicio, fim, tmin, tmax, frascos in T.tabela_5():
        if inicio is None and el16 < fim:
            return '< 400 mg', D(tmin), D(tmax), frascos
        if fim is None and el16 >= inicio:
            return '≥ 3.100 mg', D(tmin), D(tmax), frascos
        if inicio is not None and fim is not None and inicio <= el16 < fim:
            return f'{br(inicio)}–{br(fim - 1)} mg', D(tmin), D(tmax), frascos
    return '', None, None, None


def mg_do_ataque(ml):
    ml = q(ml, '0.1')
    for ponto, mg in T.TABELA_6_PONTOS.items():
        if ml == q(ponto, '0.1'):
            return mg
    return mg_int(ml * T.LEVODOPA_POR_ML)


def _num_opcional(dados, chave, rotulo, minimo, maximo, inteiro=False):
    bruto = dados.get(chave)
    if bruto in (None, ''):
        return None
    try:
        valor = D(bruto)
    except Exception:
        raise EntradaInvalida(f'Infusão: {rotulo} precisa ser um número.') from None
    if inteiro and valor != valor.to_integral_value():
        raise EntradaInvalida(f'Infusão: {rotulo} precisa ser inteiro.')
    if not minimo <= valor <= maximo:
        raise EntradaInvalida(f'Infusão: {rotulo} vai de {br(minimo)} a {br(maximo)}.')
    return valor


def primeira_dose_sugerida(ledd):
    """mg de levodopa da primeira dose da manhã, se a lista deixar claro."""
    candidatas = [l for l in ledd['linhas'] if l['periodo'] == 'vigilia' and l['el'] > 0]
    if len(candidatas) == 1:
        linha = candidatas[0]
        fator = D(MEDS[linha['codigo']]['formulacao_bula'])
        return linha['mg_por_tomada'] * fator
    return None


def calcular_infusao(caso, ledd=None):
    inf = dict(caso.get('infusao') or {})
    if ledd is None and inf.get('el') in (None, ''):
        ledd = calcular_ledd(caso)
    el = D(inf['el']) if inf.get('el') not in (None, '') else ledd['el_bula']
    if el <= 0:
        raise EntradaInvalida('EL da bula zero: sem levodopa oral na vigília não há conversão para a infusão.')
    if el > 9999:
        raise EntradaInvalida('EL acima de 9.999 mg: confira as doses.')
    horas = _num_opcional(inf, 'horas_vigilia', 'as horas de vigília', T.HORAS_VIGILIA_MIN, T.HORAS_VIGILIA_MAX,
                          inteiro=True) or D(T.HORAS_VIGILIA_PADRAO)
    conversao = str(inf.get('conversao') or '1')
    if conversao not in T.CONVERSOES:
        raise EntradaInvalida('Infusão: conversão deve ser 1, 2/3, 1/2 ou 1/3.')
    fracao = D(1) if conversao == '1' else (D(1) / D(conversao.split('/')[1]) * D(conversao.split('/')[0]))
    baixa_pct = _num_opcional(inf, 'baixa_pct', 'a taxa baixa (% abaixo da basal)', T.BAIXA_MIN, T.BAIXA_MAX, True)
    alta_pct = _num_opcional(inf, 'alta_pct', 'a taxa alta (% acima da basal)', T.ALTA_MIN, T.ALTA_MAX, True)
    horas_baixa = (_num_opcional(inf, 'horas_baixa', 'as horas na taxa baixa', 0, 24, True) or D(0)) if baixa_pct else D(0)
    horas_alta = (_num_opcional(inf, 'horas_alta', 'as horas na taxa alta', 0, 24, True) or D(0)) if alta_pct else D(0)
    if horas_baixa + horas_alta > 24:
        raise EntradaInvalida('Infusão: as horas na taxa baixa e na alta somam mais de 24.')
    extra = inf.get('extra_ml')
    extra = None if extra in (None, '', 0, '0') else f'{D(extra):.2f}'
    if extra is not None and extra not in T.TABELA_7:
        raise EntradaInvalida('Infusão: a dose extra é uma das cinco da Tabela 7 (0,10; 0,15; 0,20; 0,25; 0,30 mL).')
    extras_dia = (_num_opcional(inf, 'extras_dia', 'as doses extras previstas por dia', 0, 24, True) or D(0)) if extra else D(0)

    primeira = _num_opcional(inf, 'primeira_dose_mg', 'a primeira dose da manhã (mg)', 0, 2000)
    origem_primeira = 'informada'
    if primeira is None and ledd is not None:
        primeira = primeira_dose_sugerida(ledd)
        origem_primeira = 'deduzida: única levodopa da vigília' if primeira is not None else ''
    ataque = inf.get('ataque_ml')
    ataque_sugerido = None
    if primeira:
        ataque_sugerido = q(primeira / T.LEVODOPA_POR_ML, '0.1')
    if ataque in (None, ''):
        ataque = None
        if inf.get('ataque_auto', True) and ataque_sugerido is not None:
            ataque = min(max(ataque_sugerido, D(T.ATAQUE_MIN)), D(T.ATAQUE_MAX))
    elif ataque in ('nao', 'não', 0, '0'):
        ataque = None
    else:
        ataque = D(ataque)
        if ataque != q(ataque, '0.1') or not D(T.ATAQUE_MIN) <= ataque <= D(T.ATAQUE_MAX):
            raise EntradaInvalida('Infusão: a dose de ataque vai de 0,1 a 3,0 mL, em passos de 0,1 mL (bula, Tabela 6).')

    el16 = el / horas * 16
    basal = q(el * fracao * D(T.BIODISPONIBILIDADE) * D(T.PESO_MOLECULAR) / D(T.MG_FOSLEVODOPA_POR_ML) / horas)
    faixa, fmin, fmax, frascos_guia = faixa_tabela_5(el16 * fracao)
    baixa = q(basal * (1 - baixa_pct / 100)) if baixa_pct else None
    alta = q(basal * (1 + alta_pct / 100)) if alta_pct else None
    extra_d = D(extra) if extra else D(0)
    volume = (basal * (24 - horas_baixa - horas_alta) + (baixa or 0) * horas_baixa
              + (alta or 0) * horas_alta + extra_d * extras_dia)
    volume_basal_24h = basal * 24
    frascos = max(1, math.ceil(volume / T.ML_POR_FRASCO))
    caixas = math.ceil(D(frascos * 30) / T.FRASCOS_POR_CAIXA)

    avisos = []
    if conversao != '1':
        avisos.append(f'Conversão reduzida ({conversao}): não está na bula, que converte 100 % do EL. '
                      'É escolha clínica; a skill não recomenda nenhuma.')
    if fmin is not None and not fmin <= basal <= fmax:
        avisos.append(f'Taxa basal {br(basal, 2)} mL/h fora da faixa da Tabela 5 para o EL16 {faixa} '
                      f'({br(fmin, 2)}–{br(fmax, 2)} mL/h).')
    for nome, taxa in (('basal', basal), ('baixa', baixa), ('alta', alta)):
        if taxa is None:
            continue
        if taxa < D(T.TAXA_MINIMA):
            avisos.append(f'Taxa {nome} {br(taxa, 2)} mL/h: abaixo de 0,15 mL/h, o menor valor da Tabela 5.')
        if taxa > D(T.TAXA_MAXIMA):
            avisos.append(f'Taxa {nome} {br(taxa, 2)} mL/h: a bula diz que as taxas não devem exceder 1,04 mL/h '
                          '(≈ 4.260 mg de levodopa/dia).')
    if volume > T.VOLUME_MAXIMO_DIA:
        avisos.append(f'≈ {br(q(volume, "0.1"), 1)} mL/dia: acima de 25 mL, a dose diária máxima recomendada '
                      '(6.000 mg de foslevodopa).')
    if extra and extras_dia >= T.EXTRAS_PARA_REVER:
        avisos.append('5 ou mais doses extras por dia: a bula manda considerar rever a taxa basal.')
    if ataque_sugerido is not None and not D(T.ATAQUE_MIN) <= ataque_sugerido <= D(T.ATAQUE_MAX):
        avisos.append(f'A primeira dose da manhã equivale a ≈ {br(ataque_sugerido, 1)} mL, fora do que a bomba dá '
                      'na dose de ataque (0,1 a 3,0 mL); foi usado o limite.')

    return {
        'el': el, 'horas_vigilia': int(horas), 'conversao': conversao, 'fracao': fracao,
        'el16': mg_int(el16), 'faixa_t5': faixa, 'faixa_min': fmin, 'faixa_max': fmax, 'frascos_guia': frascos_guia,
        'basal': basal, 'baixa': baixa, 'baixa_pct': int(baixa_pct) if baixa_pct else None,
        'horas_baixa': int(horas_baixa), 'alta': alta, 'alta_pct': int(alta_pct) if alta_pct else None,
        'horas_alta': int(horas_alta), 'extra_ml': extra, 'extra_mg': T.TABELA_7.get(extra) if extra else None,
        'extras_dia': int(extras_dia), 'primeira_dose_mg': primeira, 'origem_primeira': origem_primeira,
        'ataque_ml': ataque, 'ataque_mg': mg_do_ataque(ataque) if ataque is not None else None,
        'ataque_sugerido': ataque_sugerido,
        'volume_dia': q(volume, '0.01'), 'volume_basal_24h': q(volume_basal_24h, '0.01'),
        'frascos_dia': frascos, 'frascos_fracao': q(volume / T.ML_POR_FRASCO, '0.1'), 'caixas_mes': caixas,
        'levodopa_dia_mg': mg_int(volume * T.LEVODOPA_POR_ML),
        'foslevodopa_dia_mg': mg_int(volume * T.MG_FOSLEVODOPA_POR_ML),
        'avisos': avisos,
    }


def texto_prescricao(inf):
    """Texto de prescrição/conduta no formato do Guia (p. 9). O médico edita."""
    partes = [
        'VYALEV® (foslevodopa/foscarbidopa hidratada) solução injetável 240 mg/mL + 12 mg/mL, '
        'infusão subcutânea contínua 24 h/dia pela bomba Vyafuser™.',
        f'Taxa basal {br(inf["basal"], 2)} mL/h (EL {br(mg_int(inf["el"]))} mg'
        + ('' if inf['conversao'] == '1' else f' com conversão de {inf["conversao"]}')
        + f', vigília de {inf["horas_vigilia"]} h).',
    ]
    alternativas = []
    if inf['baixa'] is not None:
        alternativas.append(f'taxa baixa {br(inf["baixa"], 2)} mL/h'
                            + (f' ({inf["horas_baixa"]} h/dia)' if inf['horas_baixa'] else ''))
    if inf['alta'] is not None:
        alternativas.append(f'taxa alta {br(inf["alta"], 2)} mL/h'
                            + (f' ({inf["horas_alta"]} h/dia)' if inf['horas_alta'] else ''))
    if alternativas:
        frase = '; '.join(alternativas)
        partes.append(frase[0].upper() + frase[1:] + '.')
    if inf['ataque_ml'] is not None:
        partes.append(f'Dose de ataque {br(inf["ataque_ml"], 1)} mL (≈ {inf["ataque_mg"]} mg de levodopa).')
    if inf['extra_ml']:
        partes.append(f'Dose extra {br(D(inf["extra_ml"]), 2)} mL (≈ {br(inf["extra_mg"])} mg de levodopa), '
                      'no máximo 1 por hora.')
    n = inf['frascos_dia']
    partes.append(f'{n} {"frascos-ampola" if n > 1 else "frasco-ampola"} por dia ({inf["caixas_mes"]} caixas por mês). '
                  'Uso contínuo.')
    return ' '.join(partes)


def calcular_tudo(caso):
    ledd = calcular_ledd(caso)
    infusao = None
    erro_infusao = ''
    if ledd['el_bula'] > 0 or (caso.get('infusao') or {}).get('el'):
        try:
            infusao = calcular_infusao(caso, ledd)
        except EntradaInvalida as exc:
            erro_infusao = str(exc)
    return {'ledd': ledd, 'infusao': infusao, 'erro_infusao': erro_infusao,
            'prescricao': texto_prescricao(infusao) if infusao else ''}
