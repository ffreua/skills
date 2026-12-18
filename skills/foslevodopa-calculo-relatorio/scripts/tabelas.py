"""Tabelas da skill foslevodopa-calculo-relatorio — fonte única dos números.

Nada aqui é inventado: cada fator, faixa ou limite traz a fonte, e o painel
interativo (assets/painel.html) recebe estes mesmos números por injeção, para
o cálculo do navegador nunca divergir do cálculo do script.

Fontes:
- JOST: Jost ST et al. Levodopa dose equivalency in Parkinson's disease:
  updated systematic review and proposals. Mov Disord. 2023;38(7):1236-52.
  doi:10.1002/mds.29410 — Tabela 3 (protocolo de conversão) e notas a–d da
  Tabela 1.
- BULA: VYALEV® (foslevodopa/foscarbidopa hidratada), bula para o profissional
  de saúde, AbbVie, Anvisa registro 1.9860.0023 — item 8, Tabelas 4 a 7,
  fórmula da nota da Tabela 5, limites de taxa, dose máxima e cuidados.
- GUIA: Guia Prático / Guia de Prescrição VYALEV®, AbbVie (BR-VYAL-260103) —
  Tabela 1 (frascos por faixa), p. 9 (taxa alta e doses extras entram na
  quantidade prescrita), p. 19–20 (ajustes de 0,03–0,05 mL/h; taxa baixa
  10–30 % abaixo e alta 5–10 % acima da basal).
"""

VERSAO_TABELAS = '1.0.0 (2026-12-18)'

# ---------------------------------------------------------------------------
# LEDD — Jost 2023, Tabela 3. `fator`: mg/dia do fármaco × fator = mg de LEDD.
# `classe`:
#   levodopa  -> entra na LEDD da levodopa (base dos inibidores da COMT)
#   comt      -> inibidor da COMT (soma fração da LEDD da levodopa)
#   outro     -> soma direto
# `formulacao_bula` (só levodopa): fator da Tabela 4 da bula para o EL
#   1 = liberação imediata, incluindo suspensão enteral;
#   0.75 = liberação sustentada, controlada ou prolongada;
#   None = não entra no EL da bula (não é levodopa oral da vigília).
# `fixo`: LEDD por dia independente da dose (Jost, nota b da Tabela 1).
# `exemplos_br`: nomes comerciais que ajudam a reconhecer a prescrição; quando
#   o produto é citado por Jost com marca internacional, a marca vai em
#   `marca_jost` e não se afirma nada sobre a comercialização no Brasil.
# ---------------------------------------------------------------------------
MEDICAMENTOS = [
    # --- levodopa ---
    dict(codigo='levodopa_li', nome='Levodopa de liberação imediata (com carbidopa ou benserazida)',
         classe='levodopa', fator=1, formulacao_bula=1,
         exemplos_br='Prolopa®, Prolopa BD®, Prolopa dispersível, Sinemet®, Cronomet®, Parkidopa®, Carbidol®, Ekson®',
         fonte='JOST', nota='mg = mg de levodopa por tomada (Prolopa 250 = 200 mg de levodopa; 125 = 100 mg).'),
    dict(codigo='levodopa_lc', nome='Levodopa de liberação controlada/prolongada (CR, HBS)',
         classe='levodopa', fator=0.75, formulacao_bula=0.75,
         exemplos_br='Prolopa HBS®, Sinemet CR®', fonte='JOST', nota=''),
    dict(codigo='levodopa_entacapona', nome='Levodopa + carbidopa + entacapona',
         classe='levodopa', fator=1, formulacao_bula=1, comt_embutido='entacapona',
         exemplos_br='Stalevo®', fonte='JOST',
         nota='A levodopa conta como liberação imediata (bula, nota 1 da Tabela 4); a entacapona da associação liga o fator da COMT para as tomadas desta linha.'),
    dict(codigo='levodopa_dupla', nome='Levodopa de dupla liberação',
         classe='levodopa', fator=0.85, formulacao_bula=0.75, marca_jost='Madopar DR®',
         exemplos_br='', fonte='JOST',
         nota='A Tabela 4 da bula não cita a dupla liberação: no EL da bula a skill usa 0,75 (liberação controlada) e avisa.'),
    dict(codigo='levodopa_er', nome='Levodopa de liberação prolongada em cápsula (IPX066)',
         classe='levodopa', fator=0.5, formulacao_bula=0.75, marca_jost='Rytary®',
         exemplos_br='', fonte='JOST', nota='LEDD ×0,5 (Jost); EL da bula ×0,75 (liberação prolongada).'),
    dict(codigo='levodopa_inalada', nome='Levodopa inalatória (cápsulas)',
         classe='levodopa', fator=0.69, formulacao_bula=None, marca_jost='Inbrija®',
         exemplos_br='', fonte='JOST', nota='Uso de resgate: fora do EL da bula.'),
    dict(codigo='lcig', nome='Levodopa/carbidopa gel intestinal (infusão jejunal) — mg de levodopa/dia',
         classe='levodopa', fator=1.11, formulacao_bula=1, marca_jost='Duodopa®',
         exemplos_br='', fonte='JOST',
         nota='Informe o total diário de levodopa da infusão em mg e 1 tomada. Bula: suspensão enteral ×1 no EL.'),
    dict(codigo='foslevodopa_sc', nome='Foslevodopa/foscarbidopa subcutânea — mg de foslevodopa/dia',
         classe='levodopa', fator=0.75, formulacao_bula=None, exemplos_br='Vyalev®', fonte='JOST',
         nota='Para quem já usa a infusão: LEDD = foslevodopa/dia × 0,75. Não entra no EL (não é levodopa oral).'),
    # --- inibidores da COMT ---
    dict(codigo='entacapona', nome='Entacapona', classe='comt', fator=0.33, fator_el_bula=1.33,
         exemplos_br='Comtan®', fonte='JOST',
         nota='LEDD: 0,33 × LEDD da levodopa das tomadas feitas com a entacapona (Jost, nota a).'),
    dict(codigo='tolcapona', nome='Tolcapona', classe='comt', fator=0.5, fator_el_bula=1.33,
         exemplos_br='Tasmar®', fonte='JOST',
         nota='LEDD: 0,5 × LEDD da levodopa das tomadas cobertas pela tolcapona (efeito de ~8 h; Jost, nota a).'),
    dict(codigo='opicapona', nome='Opicapona', classe='comt', fator=0.5, fator_el_bula=1.33,
         fator_el_pratica=1.5, exemplos_br='Ongentys®', fonte='JOST',
         nota='LEDD: 0,5 × LEDD de toda a levodopa do dia (dose única diária; Jost, nota a). EL da bula: ×1,33 como qualquer inibidor; a skill oferece ×1,5 como opção da prática clínica, sempre declarada.'),
    # --- IMAO-B ---
    dict(codigo='selegilina_oral', nome='Selegilina oral', classe='outro', fator=10,
         exemplos_br='Jumexil®, Niar®', fonte='JOST', nota=''),
    dict(codigo='selegilina_sl', nome='Selegilina sublingual', classe='outro', fator=80,
         exemplos_br='', fonte='JOST', nota=''),
    dict(codigo='rasagilina', nome='Rasagilina', classe='outro', fator=100,
         exemplos_br='Azilect®', fonte='JOST', nota=''),
    dict(codigo='safinamida', nome='Safinamida', classe='outro', fixo=150,
         exemplos_br='Xadago®', fonte='JOST',
         nota='150 mg de LEDD com 50 ou 100 mg/dia, sem multiplicar (Jost, nota b).'),
    # --- agonistas ---
    dict(codigo='pramipexol', nome='Pramipexol (dose em sal; imediato ou prolongado)', classe='outro', fator=100,
         exemplos_br='Sifrol®, Sifrol ER®, Stabil®, Mirapex®, Minérgi®', fonte='JOST',
         nota='No Brasil a dose do rótulo é a do sal (0,125; 0,25; 1 mg…). Base: use o código pramipexol_base.'),
    dict(codigo='pramipexol_base', nome='Pramipexol (dose em base)', classe='outro', fator=142.86,
         exemplos_br='', fonte='JOST', nota=''),
    dict(codigo='ropinirol', nome='Ropinirol', classe='outro', fator=20,
         exemplos_br='Requip®', fonte='JOST', nota=''),
    dict(codigo='rotigotina', nome='Rotigotina (adesivo, mg/24 h)', classe='outro', fator=30,
         exemplos_br='Neupro®', fonte='JOST', nota='Adesivo: a dose já é por 24 h (1 tomada).'),
    dict(codigo='piribedil', nome='Piribedil', classe='outro', fator=1,
         exemplos_br='Trivastal®', fonte='JOST', nota=''),
    dict(codigo='apomorfina_sc', nome='Apomorfina subcutânea (mg/dia)', classe='outro', fator=10,
         exemplos_br='', fonte='JOST', nota=''),
    dict(codigo='apomorfina_sl', nome='Apomorfina sublingual', classe='outro', fator=1.5,
         exemplos_br='', fonte='JOST', nota=''),
    dict(codigo='bromocriptina', nome='Bromocriptina', classe='outro', fator=10,
         exemplos_br='Parlodel®', fonte='JOST', nota=''),
    dict(codigo='cabergolina', nome='Cabergolina', classe='outro', fator=66.67,
         exemplos_br='Dostinex®', fonte='JOST', nota=''),
    dict(codigo='lisurida', nome='Lisurida', classe='outro', fator=100, exemplos_br='', fonte='JOST', nota=''),
    dict(codigo='pergolida', nome='Pergolida', classe='outro', fator=100, exemplos_br='', fonte='JOST', nota=''),
    dict(codigo='di_hidroergocriptina', nome='Di-hidroergocriptina (DHEC)', classe='outro', fator=5,
         exemplos_br='', fonte='JOST', nota=''),
    # --- amantadina ---
    dict(codigo='amantadina', nome='Amantadina (liberação imediata)', classe='outro', fator=1,
         exemplos_br='Mantidan®', fonte='JOST', nota=''),
    dict(codigo='amantadina_er_ads5102', nome='Amantadina de liberação prolongada (ADS-5102)', classe='outro',
         fator=1.25, marca_jost='Gocovri®', exemplos_br='', fonte='JOST', nota=''),
    dict(codigo='amantadina_er_os320', nome='Amantadina de liberação imediata/prolongada (OS320)', classe='outro',
         fator=1, marca_jost='Osmolex ER®', exemplos_br='', fonte='JOST', nota=''),
    # --- outros (regras especiais de Jost) ---
    dict(codigo='istradefilina', nome='Istradefilina', classe='istradefilina', fator=0.2,
         exemplos_br='', fonte='JOST',
         nota='0,2 × (LEDD da levodopa + LEDD do inibidor da COMT) (Jost, nota d).'),
    dict(codigo='anticolinergico', nome='Anticolinérgico (triexifenidil, biperideno, benztropina)',
         classe='anticolinergico', fator=100, exemplos_br='Artane®, Akineton®', fonte='JOST',
         nota='100 mg por dose só se aquela dose melhora o UPDRS-III em ≥ 5 pontos (Jost, nota c); sem isso, não conta.'),
    dict(codigo='zonisamida', nome='Zonisamida', classe='zonisamida', fixo=100, exemplos_br='', fonte='JOST',
         nota='Jost propõe 100 mg (25 ou 50 mg/dia), mas diz que a conversão não deve ser usada fora do Japão: a skill não soma.'),
]

# ---------------------------------------------------------------------------
# VYALEV® — bula, item 8, e Guia.
# ---------------------------------------------------------------------------
BIODISPONIBILIDADE = 0.92      # fórmula da nota da Tabela 5 (bula) / Tabela 1 (guia)
PESO_MOLECULAR = 1.41          # razão foslevodopa:levodopa 1,41:1
MG_FOSLEVODOPA_POR_ML = 240    # 1 mL = 240 mg de foslevodopa + 12 mg de foscarbidopa
LEVODOPA_POR_ML = 170          # 0,1 mL ≈ 17 mg de levodopa (Tabelas 6 e 7)
ML_POR_FRASCO = 10             # frasco de 10 mL (2.400 mg de foslevodopa); descarte do não usado em 24 h
FRASCOS_POR_CAIXA = 7
TAXA_MINIMA = 0.15             # menor valor da Tabela 5
TAXA_MAXIMA = 1.04             # "não devem exceder 1,04 mL/h" (≈ 4.260 mg de levodopa/dia)
VOLUME_MAXIMO_DIA = 25         # dose diária máxima recomendada: 6.000 mg de foslevodopa = 25 mL
EXTRAS_PARA_REVER = 5          # ≥ 5 doses extras/24 h → considerar rever a basal
ATAQUE_MIN, ATAQUE_MAX = 0.1, 3.0   # bomba: 0,1 a 3,0 mL em passos de 0,1
HORAS_VIGILIA_MIN, HORAS_VIGILIA_MAX, HORAS_VIGILIA_PADRAO = 8, 24, 16
FATOR_COMT_BULA = 1.33
FATOR_OPICAPONA_PRATICA = 1.5

# Tabela 5 (bula) = Tabela 1 (guia): taxas nos limites de cada faixa de 100 mg de EL16.
_TAXAS_T5 = ['0.15', '0.17', '0.20', '0.24', '0.27', '0.30', '0.34', '0.37', '0.40', '0.44',
             '0.47', '0.51', '0.54', '0.57', '0.61', '0.64', '0.68', '0.71', '0.74', '0.78',
             '0.81', '0.84', '0.88', '0.91', '0.94', '0.98', '1.01', '1.04']


def tabela_5():
    """[(EL16 de, EL16 até (exclusivo), taxa mín, taxa máx, frascos do guia)]."""
    faixas = [(None, 400, 0.15, 0.15, 1)]
    for i in range(len(_TAXAS_T5) - 1):
        inicio = 400 + 100 * i
        frascos = 1 if inicio < 1200 else (2 if inicio < 2400 else 3)
        faixas.append((inicio, inicio + 100, float(_TAXAS_T5[i]), float(_TAXAS_T5[i + 1]), frascos))
    faixas.append((3100, None, 1.04, 1.04, 3))
    return faixas


# Tabela 6: volume da dose inicial (ataque) × EL aproximado.
TABELA_6 = [('0,6', 0.6, 0.6, 100, 100), ('0,9–1,2', 0.9, 1.2, 150, 200),
            ('1,5–1,8', 1.5, 1.8, 250, 300), ('2,0', 2.0, 2.0, 350, 350)]
# Pontos exatos da Tabela 6 (mL → mg aproximado), usados para escrever "≈ N mg".
TABELA_6_PONTOS = {0.6: 100, 0.9: 150, 1.2: 200, 1.5: 250, 1.8: 300, 2.0: 350}

# Tabela 7: as cinco doses extras.
TABELA_7 = {'0.10': 17, '0.15': 25.5, '0.20': 34, '0.25': 42.5, '0.30': 51}

# Guia p. 20: taxas alternativas.
BAIXA_MIN, BAIXA_MAX = 10, 30   # % abaixo da basal
ALTA_MIN, ALTA_MAX = 5, 10      # % acima da basal

# Conversão: 100 % é a da bula; as reduzidas são escolha clínica fora da bula.
CONVERSOES = {'1': 1.0, '2/3': 2 / 3, '1/2': 0.5, '1/3': 1 / 3}

CONTRAINDICACOES_BULA = [
    'hipersensibilidade à foslevodopa, levodopa, foscarbidopa ou carbidopa ou a qualquer componente da formulação',
    'glaucoma de ângulo fechado',
    'doença cardiovascular, cerebrovascular, endócrina, renal, hepática, hematológica ou pulmonar não compensada (incluindo asma brônquica)',
    'uso concomitante de inibidores não seletivos da MAO ou seletivos da MAO-A (suspender ≥ 2 semanas antes); IMAO-B na dose recomendada pode ser mantido',
    'lesões cutâneas suspeitas ou não diagnosticadas ou história de melanoma',
    'uso concomitante de amina simpaticomimética (epinefrina, norepinefrina, isoproterenol)',
    'condições em que fármacos com atividade adrenérgica são contraindicados (feocromocitoma, hipertireoidismo, síndrome de Cushing)',
]


def dados_para_painel():
    """O que o painel HTML recebe (mesmos números, nenhum a mais)."""
    return {
        'versao': VERSAO_TABELAS,
        'medicamentos': MEDICAMENTOS,
        'bula': {
            'biodisponibilidade': BIODISPONIBILIDADE, 'peso_molecular': PESO_MOLECULAR,
            'mg_por_ml': MG_FOSLEVODOPA_POR_ML, 'levodopa_por_ml': LEVODOPA_POR_ML,
            'ml_por_frasco': ML_POR_FRASCO, 'frascos_por_caixa': FRASCOS_POR_CAIXA,
            'taxa_minima': TAXA_MINIMA, 'taxa_maxima': TAXA_MAXIMA,
            'volume_maximo_dia': VOLUME_MAXIMO_DIA, 'extras_para_rever': EXTRAS_PARA_REVER,
            'ataque_min': ATAQUE_MIN, 'ataque_max': ATAQUE_MAX,
            'fator_comt_bula': FATOR_COMT_BULA, 'fator_opicapona_pratica': FATOR_OPICAPONA_PRATICA,
            'tabela_5': tabela_5(), 'tabela_6_pontos': {str(k): v for k, v in TABELA_6_PONTOS.items()},
            'tabela_7': TABELA_7, 'conversoes': CONVERSOES,
            'baixa': [BAIXA_MIN, BAIXA_MAX], 'alta': [ALTA_MIN, ALTA_MAX],
        },
    }
