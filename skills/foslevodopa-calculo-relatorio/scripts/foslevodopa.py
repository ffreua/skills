#!/usr/bin/env python3
"""foslevodopa — LEDD (Jost 2023), EL da bula e infusão de VYALEV®, com relatório.

Uso (Python 3.9+, sem dependências):

  python foslevodopa.py medicamentos                 # catálogo com fatores e fontes
  python foslevodopa.py reconhecer receita.txt       # texto livre → linhas sugeridas (JSON)
  python foslevodopa.py calcular caso.json           # tabelas em Markdown (+ --json)
  python foslevodopa.py painel caso.json -o painel.html     # painel interativo offline
  python foslevodopa.py relatorio caso.json -o relatorio.docx
  python foslevodopa.py privacidade caso.json        # bloqueia identificadores do paciente
  python foslevodopa.py medico --mostrar | --salvar medico.json
  python foslevodopa.py exemplo > caso.json          # caso sintético para começar
  python foslevodopa.py testar                       # autoteste com contas feitas à mão

Apoio ao cálculo: a prescrição, o início em ambiente médico e a titulação são
do médico (bula, item 8). Nenhum dado do paciente sai da máquina.
"""
import argparse
import json
import os
import re
import sys
from decimal import Decimal
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))

import motor as M  # noqa: E402
import tabelas as T  # noqa: E402

RAIZ = AQUI.parent
MODELO = RAIZ / 'assets' / 'modelo-relatorio-vyalev.docx'
PAINEL = RAIZ / 'assets' / 'painel.html'
PERFIL = Path(os.environ.get('FOSLEVODOPA_PERFIL', Path.home() / '.foslevodopa' / 'medico.json'))

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')


def _json_padrao(o):
    if isinstance(o, Decimal):
        return float(o) if o != o.to_integral_value() else int(o)
    raise TypeError(type(o))


def ler_caso(caminho):
    texto = sys.stdin.read() if caminho == '-' else Path(caminho).read_text(encoding='utf-8')
    caso = json.loads(texto)
    if not caso.get('medico') and PERFIL.exists():
        caso['medico'] = json.loads(PERFIL.read_text(encoding='utf-8'))
    return caso


# ---------------------------------------------------------------------------
# privacidade
# ---------------------------------------------------------------------------

_PROIBIDAS = {'nome', 'nome_paciente', 'iniciais', 'cpf', 'rg', 'cns', 'cartao_sus', 'carteirinha', 'prontuario',
              'nascimento', 'data_nascimento', 'endereco', 'telefone', 'celular', 'email', 'mae', 'nome_mae'}
_PADROES = [
    (r'\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b', 'número com formato de CPF'),
    (r'\b\d{3}\s?\d{4}\s?\d{4}\s?\d{4}\b', 'número com formato de cartão SUS'),
    (r'[\w.+-]+@[\w-]+\.[\w.]+', 'endereço de e-mail'),
    (r'\(?\b\d{2}\)?\s?9?\d{4}-?\d{4}\b', 'número com formato de telefone'),
    (r'\b(?:0?[1-9]|[12]\d|3[01])/(?:0?[1-9]|1[0-2])/(?:19|20)\d{2}\b', 'data completa (nascimento?)'),
]


def checar_privacidade(caso):
    """Lista de problemas encontrados no que se refere ao PACIENTE (o médico pode se identificar)."""
    problemas = []
    alvo = {k: v for k, v in caso.items() if k not in ('medico', 'relatorio')}

    def varrer(no, caminho):
        if isinstance(no, dict):
            for k, v in no.items():
                if k.lower() in _PROIBIDAS and v not in (None, '', []):
                    problemas.append(f'{caminho}{k}: campo de identificação do paciente — retire (o relatório já '
                                     'deixa o campo para o médico completar).')
                varrer(v, f'{caminho}{k}.')
        elif isinstance(no, list):
            for i, v in enumerate(no):
                varrer(v, f'{caminho}{i}.')
        elif isinstance(no, str):
            for padrao, rotulo in _PADROES:
                if re.search(padrao, no):
                    problemas.append(f'{caminho.rstrip(".")}: contém {rotulo} — retire.')
    varrer(alvo, '')
    return problemas


# ---------------------------------------------------------------------------
# saída em Markdown
# ---------------------------------------------------------------------------

def md_calculo(calc):
    L = calc['ledd']
    linhas = ['## LEDD e EL da bula', '',
              '| Medicamento | mg/tomada | Tomadas/dia | mg/dia | Período | LEDD (Jost 2023) | EL da bula |',
              '|---|---:|---:|---:|---|---:|---:|']
    for l in L['linhas']:
        linhas.append(f"| {l['descricao']} | {M.br(l['mg_por_tomada'])} | {l['tomadas_dia']} | {M.br(l['mg_dia'])} | "
                      f"{ {'vigilia': 'vigília', 'noturna': 'noturna', 'resgate': 'resgate'}.get(l['periodo'], '—') } | "
                      f"{M.br(M.q(l['ledd'], '0.1')) if l['ledd'] else ('—' if not l['nota'] else '0')} | "
                      f"{M.br(M.q(l['el'], '0.1')) if l['el'] else '—'} |")
    linhas += ['',
               f"- **LEDD total (Jost 2023): {M.br(M.mg_int(L['ledd_total']))} mg/dia** "
               f"(levodopa {M.br(M.mg_int(L['ledd_levodopa']))} + inibidor da COMT {M.br(M.mg_int(L['ledd_comt']))} "
               f"+ outros {M.br(M.mg_int(L['ledd_outros']))})",
               f"- **EL da bula (Tabela 4): {M.br(M.mg_int(L['el_bula']))} mg** — levodopa oral da vigília "
               f"{M.br(M.mg_int(L['el_vigilia_sem_comt']))} mg"
               + (f" × {M.br(L['fator_el'])} ({L['comt_nome'].lower()})" if L['comt'] else '')]
    notas = [f"{l['descricao']}: {l['nota']}" for l in L['linhas'] if l['nota']]
    if notas:
        linhas += ['', '**Notas:** ' + ' · '.join(notas)]
    inf = calc['infusao']
    if inf:
        linhas += ['', '## Infusão de VYALEV® (bula, item 8)', '',
                   '| Parâmetro | Valor |', '|---|---|',
                   f"| EL / horas de vigília | {M.br(M.mg_int(inf['el']))} mg / {inf['horas_vigilia']} h "
                   f"(EL16 {M.br(inf['el16'])} mg) |",
                   f"| Conversão | {'100 % (bula)' if inf['conversao'] == '1' else inf['conversao'] + ' (fora da bula)'} |",
                   f"| **Taxa basal** | **{M.br(inf['basal'], 2)} mL/h** |",
                   f"| Faixa da Tabela 5 | EL16 {inf['faixa_t5']}: {M.br(inf['faixa_min'], 2)}–{M.br(inf['faixa_max'], 2)} mL/h |"]
        if inf['baixa'] is not None:
            linhas.append(f"| Taxa baixa | {M.br(inf['baixa'], 2)} mL/h (−{inf['baixa_pct']}%"
                          + (f", {inf['horas_baixa']} h/dia" if inf['horas_baixa'] else '') + ') |')
        if inf['alta'] is not None:
            linhas.append(f"| Taxa alta | {M.br(inf['alta'], 2)} mL/h (+{inf['alta_pct']}%"
                          + (f", {inf['horas_alta']} h/dia" if inf['horas_alta'] else '') + ') |')
        if inf['extra_ml']:
            linhas.append(f"| Dose extra | {M.br(M.D(inf['extra_ml']), 2)} mL (≈ {M.br(inf['extra_mg'])} mg), máx. 1/h"
                          + (f"; {inf['extras_dia']} previstas/dia" if inf['extras_dia'] else '') + ' |')
        if inf['ataque_ml'] is not None:
            origem = f" — 1ª dose da manhã {M.br(M.q(inf['primeira_dose_mg'], '0.1'))} mg ({inf['origem_primeira']})" \
                if inf['primeira_dose_mg'] else ''
            linhas.append(f"| Dose de ataque | {M.br(inf['ataque_ml'], 1)} mL (≈ {inf['ataque_mg']} mg){origem} |")
        linhas += [f"| Volume previsto | ≈ {M.br(M.q(inf['volume_dia'], '0.1'), 1)} mL/dia "
                   f"(≈ {M.br(inf['levodopa_dia_mg'])} mg de levodopa) |",
                   f"| **Frascos** | **{inf['frascos_dia']}/dia · {inf['caixas_mes']} caixas/mês** "
                   f"(guia, Tabela 1, para esta faixa: {inf['frascos_guia']}/dia) |"]
        linhas += ['', '**Texto para a prescrição (editável):**', '', '> ' + calc['prescricao']]
    elif calc['erro_infusao']:
        linhas += ['', f"**Infusão não calculada:** {calc['erro_infusao']}"]
    avisos = L['avisos'] + (inf['avisos'] if inf else [])
    if avisos:
        linhas += ['', '## Avisos', ''] + [f'- ⚠️ {a}' for a in avisos]
    linhas += ['', '_Apoio ao cálculo. A prescrição, o início em ambiente médico/hospitalar e a titulação são do '
               'médico (bula, item 8). Fontes: Jost et al., Mov Disord 2023; bula VYALEV® (Anvisa 1.9860.0023); '
               'Guia de Prescrição VYALEV®._']
    return '\n'.join(linhas)


# ---------------------------------------------------------------------------
# painel
# ---------------------------------------------------------------------------

def gerar_painel(caso, saida):
    html = PAINEL.read_text(encoding='utf-8')
    limpo = {k: v for k, v in caso.items() if k in ('medicamentos', 'infusao', 'opcoes', 'paciente')}
    limpo['paciente'] = {'sexo': (caso.get('paciente') or {}).get('sexo')}
    dados = json.dumps({'tabelas': T.dados_para_painel(), 'caso': limpo}, ensure_ascii=False, default=_json_padrao)
    dados = dados.replace('</', '<\\/')
    html = html.replace('/*__DADOS__*/null', dados)
    Path(saida).write_text(html, encoding='utf-8')
    return saida


# ---------------------------------------------------------------------------
# comandos
# ---------------------------------------------------------------------------

def cmd_medicamentos(args):
    print('| Código | Medicamento | Fator LEDD | EL da bula | Exemplos | Nota |')
    print('|---|---|---|---|---|---|')
    for m in T.MEDICAMENTOS:
        fator = f"{M.br(m['fixo'])} mg fixos" if m.get('fixo') is not None else f"× {M.br(m['fator'])}"
        if m['classe'] == 'comt':
            fator = f"{M.br(m['fator'])} × LEDD da levodopa"
            el = f"× {M.br(m['fator_el_bula'])} na soma" + (' (prática: × 1,5)' if m.get('fator_el_pratica') else '')
        elif m['classe'] == 'levodopa':
            el = f"× {M.br(m['formulacao_bula'])}" if m['formulacao_bula'] is not None else 'não entra'
        else:
            el = 'não entra'
        exemplos = m.get('exemplos_br') or (f"citado por Jost como {m['marca_jost']}" if m.get('marca_jost') else '')
        print(f"| `{m['codigo']}` | {m['nome']} | {fator} | {el} | {exemplos} | {m.get('nota', '')} |")


def cmd_reconhecer(args):
    import reconhecer as R
    texto = sys.stdin.read() if args.arquivo == '-' else Path(args.arquivo).read_text(encoding='utf-8')
    print(json.dumps(R.reconhecer(texto), ensure_ascii=False, indent=2))


def cmd_calcular(args):
    caso = ler_caso(args.caso)
    problemas = checar_privacidade(caso)
    if problemas:
        print('Pare: o caso tem dado que identifica o paciente.\n- ' + '\n- '.join(problemas), file=sys.stderr)
        return 2
    calc = M.calcular_tudo(caso)
    if args.json:
        print(json.dumps(calc, ensure_ascii=False, indent=2, default=_json_padrao))
    else:
        print(md_calculo(calc))
    return 0


def cmd_painel(args):
    caso = ler_caso(args.caso)
    problemas = checar_privacidade(caso)
    if problemas:
        print('Pare: o caso tem dado que identifica o paciente.\n- ' + '\n- '.join(problemas), file=sys.stderr)
        return 2
    M.calcular_tudo(caso)  # valida antes de gerar
    print(gerar_painel(caso, args.saida))
    return 0


def cmd_relatorio(args):
    import relatorio as REL
    caso = ler_caso(args.caso)
    problemas = checar_privacidade(caso)
    if problemas:
        print('Pare: o caso tem dado que identifica o paciente.\n- ' + '\n- '.join(problemas), file=sys.stderr)
        return 2
    resultado = REL.gerar(caso, str(MODELO), args.saida)
    print(f"Relatório: {resultado['saida']}")
    print('Para o médico completar no Word (em amarelo): ' + '; '.join(resultado['pendencias']) + '.')
    return 0


def cmd_privacidade(args):
    caso = ler_caso(args.caso)
    problemas = checar_privacidade(caso)
    if problemas:
        print('- ' + '\n- '.join(problemas))
        return 2
    print('OK: nenhum identificador do paciente encontrado no caso.')
    return 0


def cmd_medico(args):
    if args.salvar:
        dados = json.loads(Path(args.salvar).read_text(encoding='utf-8'))
        PERFIL.parent.mkdir(parents=True, exist_ok=True)
        PERFIL.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding='utf-8')
        print(f'Perfil do médico salvo em {PERFIL} (fica só nesta máquina).')
    elif args.apagar:
        if PERFIL.exists():
            PERFIL.unlink()
        print('Perfil do médico apagado.')
    else:
        print(PERFIL.read_text(encoding='utf-8') if PERFIL.exists() else '{}')
    return 0


EXEMPLO = {
    '_comentario': 'Caso SINTÉTICO. Nunca ponha aqui nome, iniciais, nascimento, CPF ou outro dado do paciente.',
    'paciente': {'sexo': 'M', 'ano_diagnostico': 2020},
    'medicamentos': [
        {'codigo': 'levodopa_li', 'descricao': 'Levodopa/carbidopa 250/25 mg (Parkidopa)', 'mg_por_tomada': 187.5,
         'dose_tomada_texto': '3/4 comp', 'tomadas_dia': 5, 'periodo': 'vigilia'},
        {'codigo': 'pramipexol', 'descricao': 'Pramipexol de liberação prolongada (Minérgi) 0,75 mg',
         'mg_por_tomada': 0.75, 'dose_tomada_texto': '1 comp', 'tomadas_dia': 1},
        {'codigo': 'amantadina', 'descricao': 'Amantadina (Mantidan)', 'mg_por_tomada': 200,
         'dose_tomada_texto': '200 mg', 'tomadas_dia': 1},
    ],
    'opcoes': {'opicapona_fator_pratica': False},
    'infusao': {'horas_vigilia': 18, 'conversao': '1', 'baixa_pct': 30, 'horas_baixa': 6, 'alta_pct': 10,
                'horas_alta': 0, 'extra_ml': '0.20', 'extras_dia': 0},
    'clinico': {'off_h_dia': 3, 'tomadas_levodopa_dia': 5, 'fonte_dados': 'avaliação clínica em consultório',
                'local_inicio': None, 'riscos': None, 'alternativas': None},
    'relatorio': {'data_consulta_ans': None},
}


def cmd_exemplo(args):
    print(json.dumps(EXEMPLO, ensure_ascii=False, indent=2))


def cmd_testar(args):
    import testes
    return testes.rodar(verbose=args.verbose)


def main(argv=None):
    p = argparse.ArgumentParser(prog='foslevodopa', description=__doc__.split('\n\n')[0])
    sub = p.add_subparsers(dest='cmd', required=True)
    sub.add_parser('medicamentos').set_defaults(f=cmd_medicamentos)
    s = sub.add_parser('reconhecer'); s.add_argument('arquivo'); s.set_defaults(f=cmd_reconhecer)
    s = sub.add_parser('calcular'); s.add_argument('caso'); s.add_argument('--json', action='store_true')
    s.set_defaults(f=cmd_calcular)
    s = sub.add_parser('painel'); s.add_argument('caso'); s.add_argument('-o', '--saida', default='painel-foslevodopa.html')
    s.set_defaults(f=cmd_painel)
    s = sub.add_parser('relatorio'); s.add_argument('caso')
    s.add_argument('-o', '--saida', default='relatorio-vyalev.docx'); s.set_defaults(f=cmd_relatorio)
    s = sub.add_parser('privacidade'); s.add_argument('caso'); s.set_defaults(f=cmd_privacidade)
    s = sub.add_parser('medico'); g = s.add_mutually_exclusive_group()
    g.add_argument('--salvar'); g.add_argument('--mostrar', action='store_true'); g.add_argument('--apagar', action='store_true')
    s.set_defaults(f=cmd_medico)
    sub.add_parser('exemplo').set_defaults(f=cmd_exemplo)
    s = sub.add_parser('testar'); s.add_argument('-v', '--verbose', action='store_true'); s.set_defaults(f=cmd_testar)
    args = p.parse_args(argv)
    try:
        return args.f(args) or 0
    except M.EntradaInvalida as exc:
        print(f'Erro de preenchimento: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
