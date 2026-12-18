"""Prescrição em texto livre → linhas sugeridas da LEDD, por regras fixas (sem IA).

Uma medicação por linha, como o médico escreve: "Prolopa BD 100/25 1 cp 8/8h",
"Sifrol ER 0,75 mg 1x/dia", "Stalevo 150 1 cp às 7h, 11h e 15h".

O que sai daqui é SUGESTÃO. Toda linha volta com o texto original ao lado e
precisa ser conferida pelo médico antes de entrar na conta; a que a regra não
entendeu volta com o aviso e os campos vazios — chutar um número numa conta de
dose seria pior que não sugerir nada.
"""
import re
import unicodedata

from tabelas import MEDICAMENTOS

NOMES = {m['codigo']: m['nome'] for m in MEDICAMENTOS}
CLASSE = {m['codigo']: m['classe'] for m in MEDICAMENTOS}

_LEVODOPA = r'\b(?:levodopa|prolopa|sinemet|cronomet|ekson|parkidopa|carbidol|madopar)\b'
_CONTROLADA = r'\b(?:hbs|cr|lp|xr)\b|libera\w* (?:prolongada|controlada|lenta)'
_BENSERAZIDA = r'\b(?:prolopa|ekson|madopar)\b'
# Prolopa/Ekson se escrevem pelo peso somado: 250 = 200 mg de levodopa, 125 = 100, 62,5 = 50.
_PESO_SOMADO = {'250': 200, '125': 100, '62.5': 50}

_RECONHECER = (
    ('pramipexol', r'\b(?:pramipexol\w*|sifrol|stabil|mirapex|minergi)\b'),
    ('ropinirol', r'\b(?:ropinirol\w*|requip)\b'),
    ('rotigotina', r'\b(?:rotigotina|neupro)\b'),
    ('rasagilina', r'\b(?:rasagilina|azilect)\b'),
    ('selegilina', r'\b(?:selegilina|jumexil|niar)\b'),
    ('safinamida', r'\b(?:safinamida|xadago)\b'),
    ('amantadina', r'\b(?:amantadina|mantidan)\b'),
    ('apomorfina', r'\b(?:apomorfina)\b'),
    ('piribedil', r'\b(?:piribedil|trivastal)\b'),
    ('bromocriptina', r'\b(?:bromocriptina|parlodel)\b'),
    ('cabergolina', r'\b(?:cabergolina|dostinex)\b'),
    ('istradefilina', r'\b(?:istradefilina|nourianz)\b'),
    ('anticolinergico', r'\b(?:triexifenidil\w*|trihexifenidil\w*|artane|biperideno|akineton|benztropina)\b'),
    ('zonisamida', r'\b(?:zonisamida|zonegran)\b'),
    ('foslevodopa_sc', r'\b(?:foslevodopa|vyalev)\b'),
    ('entacapona', r'\b(?:entacapona|comtan)\b'),
    ('opicapona', r'\b(?:opicapona|ongentys)\b'),
    ('tolcapona', r'\b(?:tolcapona|tasmar)\b'),
)

_EXTENSO = {'uma': 1, 'um': 1, 'duas': 2, 'dois': 2, 'tres': 3, 'quatro': 4, 'cinco': 5, 'seis': 6}
_NUM = r'\d+(?:[.,]\d+)?'
_CP = r'(?:cp|cps|comp\w*|caps\w*|drg|dragea\w*|tab\w*)'


def normalizar(texto):
    texto = (texto or '').replace('½', ' meio ').replace('¾', ' 3/4 ').replace('¼', ' 1/4 ')
    texto = unicodedata.normalize('NFD', texto.lower())
    texto = ''.join(c for c in texto if unicodedata.category(c) != 'Mn')
    return re.sub(r'\s+', ' ', texto).strip()


def _n(texto):
    return float(texto.replace(',', '.'))


def _limpo(valor):
    valor = round(valor, 3)
    return int(valor) if valor == int(valor) else valor


def _tomadas(texto):
    periodo = 'vigilia'
    if re.search(r'\b(?:se necessario|sos|s/n|resgate)\b', texto):
        periodo = 'resgate'
    elif re.search(r'\b(?:ao deitar|a noite|noturn\w*|antes de dormir)\b', texto):
        periodo = 'noturna'
    achado = re.search(r'\b(?:de\s*)?(\d{1,2})\s*/\s*(\d{1,2})\s*h(?:oras?)?\b', texto)
    if achado and achado.group(1) == achado.group(2) and int(achado.group(1)) and 24 % int(achado.group(1)) == 0:
        return 24 // int(achado.group(1)), periodo, texto.replace(achado.group(0), ' ')
    achado = re.search(r'a cada (\d{1,2})\s*h', texto)
    if achado and int(achado.group(1)) and 24 % int(achado.group(1)) == 0:
        return 24 // int(achado.group(1)), periodo, texto.replace(achado.group(0), ' ')
    achado = re.search(r'\b(\d{1,2})\s*x\b', texto)
    if achado:
        return int(achado.group(1)), periodo, texto.replace(achado.group(0), ' ')
    achado = re.search(r'\b(\d{1,2}|uma|um|duas|dois|tres|quatro|cinco|seis)\s*vez(?:es)?\b', texto)
    if achado:
        bruto = achado.group(1)
        return int(_EXTENSO.get(bruto, bruto)), periodo, texto.replace(achado.group(0), ' ')
    horarios = re.findall(r'\b\d{1,2}\s*h(?:\d{2})?\b', texto)
    if len(horarios) >= 2:
        for h in horarios:
            texto = texto.replace(h, ' ', 1)
        return len(horarios), periodo, texto
    if re.search(r'\b(?:dose unica|ao deitar|a noite|antes de dormir)\b', texto):
        return 1, periodo, texto
    return None, periodo, texto


def _comprimidos(texto):
    achado = re.search(rf'(?:^|\s)(\d)\s+(?:e\s+)?(?:meio|1/2)\b\s*(?:{_CP})?', texto)
    if achado:
        return int(achado.group(1)) + 0.5, texto.replace(achado.group(0), ' ')
    achado = re.search(rf'(?:^|\s)(1|3)/4\s*(?:de\s*)?(?:{_CP})?(?=\s|$)', texto)
    if achado:
        return int(achado.group(1)) / 4, texto.replace(achado.group(0), ' ')
    achado = re.search(rf'(?:^|\s)(?:meio\s*(?:{_CP})?|1/2\s*{_CP})', texto)
    if achado:
        return 0.5, texto.replace(achado.group(0), ' ')
    achado = re.search(rf'\b({_NUM})\s*{_CP}\b', texto)
    if achado and 0 < _n(achado.group(1)) <= 4:
        return _n(achado.group(1)), texto.replace(achado.group(0), ' ')
    return 1.0, texto


def _dose(texto, levodopa, benserazida):
    texto = re.sub(r'/\s*24\s*h\b', ' ', texto)
    if levodopa:
        achado = re.search(rf'({_NUM})\s*(?:mg)?\s*/\s*({_NUM})(?:\s*(?:mg)?\s*/\s*({_NUM}))?', texto)
        if achado:
            numeros = [_n(x) for x in achado.groups() if x]
            return numeros[0] if len(numeros) == 3 else max(numeros)
    achado = re.search(rf'\b({_NUM})\s*mg\b', texto) or re.search(rf'\b({_NUM})\b', texto)
    if not achado:
        return None
    bruto = achado.group(1).replace(',', '.')
    if levodopa and benserazida and bruto in _PESO_SOMADO:
        return float(_PESO_SOMADO[bruto])
    return _n(bruto)


def reconhecer_linha(original):
    texto = normalizar(original)
    if not texto:
        return None
    stalevo = bool(re.search(r'\bstalevo\b', texto)) or (
        bool(re.search(r'\blevodopa\b', texto)) and bool(re.search(r'\bentacapona\b', texto)))
    codigo = None
    if stalevo:
        codigo = 'levodopa_entacapona'
    elif re.search(_LEVODOPA, texto):
        codigo = 'levodopa_lc' if re.search(_CONTROLADA, texto) else 'levodopa_li'
    else:
        for candidato, padrao in _RECONHECER:
            if re.search(padrao, texto):
                codigo = candidato
                break
        if codigo == 'selegilina':
            codigo = 'selegilina_sl' if re.search(r'\b(?:sublingual|sl)\b', texto) else 'selegilina_oral'
        if codigo == 'apomorfina':
            codigo = 'apomorfina_sl' if re.search(r'\b(?:sublingual|sl)\b', texto) else 'apomorfina_sc'
    if codigo is None:
        return {'original': original, 'codigo': None, 'aviso': 'não reconhecido como antiparkinsoniano'}

    levodopa = CLASSE[codigo] == 'levodopa'
    tomadas, periodo, resto = _tomadas(re.sub(r'/\s*24\s*h(?:oras)?\b', ' ', texto))
    if codigo in ('rotigotina', 'foslevodopa_sc') and tomadas is None:
        tomadas = 1
    comprimidos, resto = _comprimidos(resto)
    por_unidade = _dose(resto, levodopa, bool(re.search(_BENSERAZIDA, texto)))
    mg = por_unidade * comprimidos if por_unidade else None
    if mg is not None and not 0 < mg <= 4000:
        mg = None
    if tomadas is not None and not 1 <= tomadas <= 24:
        tomadas = None
    linha = {
        'original': original, 'codigo': codigo, 'nome': NOMES[codigo],
        'mg_por_tomada': _limpo(mg) if mg is not None else None,
        'tomadas_dia': tomadas,
        'periodo': periodo if levodopa else None,
        'conferido': False,
        'aviso': '' if (mg is not None and tomadas is not None) else 'não consegui ler a dose ou as tomadas',
    }
    if comprimidos != 1 and por_unidade:
        frac = {0.25: '1/4', 0.5: '1/2', 0.75: '3/4'}.get(comprimidos % 1, '')
        inteiro = int(comprimidos)
        if frac and inteiro:
            linha['dose_tomada_texto'] = f'{inteiro} {frac} comp'
        elif frac:
            linha['dose_tomada_texto'] = f'{frac} comp'
        else:
            linha['dose_tomada_texto'] = f'{_limpo(comprimidos)} comp'
    elif por_unidade and re.search(_CP, texto):
        linha['dose_tomada_texto'] = '1 comp'
    return linha


def reconhecer(texto):
    linhas = [l for l in (texto or '').splitlines() if l.strip()]
    resultado = [reconhecer_linha(l) for l in linhas]
    return [r for r in resultado if r]
