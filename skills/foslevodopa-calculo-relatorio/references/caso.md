# `caso.json`

Um arquivo por caso, no diretório de trabalho. **Nunca** inclua nome, iniciais, nascimento, CPF, carteirinha, prontuário, endereço ou telefone do paciente — `privacidade` recusa.

```json
{
  "paciente": { "sexo": "F", "ano_diagnostico": 2019 },
  "medicamentos": [
    { "codigo": "levodopa_li", "descricao": "Levodopa/benserazida 200/50 mg (Prolopa 250)",
      "mg_por_tomada": 200, "dose_tomada_texto": "1 comp", "tomadas_dia": 5, "periodo": "vigilia" },
    { "codigo": "levodopa_lc", "descricao": "Prolopa HBS 125", "mg_por_tomada": 100,
      "tomadas_dia": 1, "periodo": "noturna" },
    { "codigo": "entacapona", "descricao": "Entacapona 200 mg (Comtan)", "mg_por_tomada": 200,
      "tomadas_dia": 5 },
    { "codigo": "pramipexol", "descricao": "Pramipexol 1 mg", "mg_por_tomada": 1, "tomadas_dia": 3 }
  ],
  "opcoes": { "opicapona_fator_pratica": false },
  "infusao": {
    "horas_vigilia": 16, "conversao": "1",
    "primeira_dose_mg": 200,
    "baixa_pct": 30, "horas_baixa": 8,
    "alta_pct": 10, "horas_alta": 0,
    "extra_ml": "0.20", "extras_dia": 2
  },
  "clinico": {
    "off_h_dia": 4, "tomadas_levodopa_dia": 5,
    "fonte_dados": "diário motor de 3 dias (Hauser) e avaliação clínica em consultório",
    "discinesia_h_dia": 2, "acinesia_matinal": true, "hoehn_yahr": "3",
    "impacto_funcional": null, "quadro_atual": null, "criterios_diagnosticos": null,
    "riscos": ["Risco de queda e de fratura, agravado pelos períodos OFF e pelo OFF imprevisível."],
    "alternativas": [
      { "farmaco": "Levodopa/benserazida (Prolopa)", "dose": "1.000 mg de levodopa/dia em 5 tomadas",
        "periodo": "desde 2019", "resultado": "flutuações motoras com 4 h de OFF/dia e discinesias de pico" }
    ],
    "dbs": "contraindicada por comprometimento cognitivo",
    "ablativa": null,
    "local_inicio": "Hospital X — unidade de internação"
  },
  "relatorio": { "data": "18/12/2026", "data_consulta_ans": "17/12/2026" },
  "medico": { "nome": "…", "especialidade": "Neurologia · Distúrbios do Movimento", "crm": "…", "uf": "SP",
              "rqe": "…", "clinica": "…", "endereco": "…", "cidade": "São Paulo",
              "titulo_assinatura": "Neurologista — Distúrbios do Movimento",
              "qualificacao": "Neurologista especialista em distúrbios do movimento" }
}
```

## Campos

**`medicamentos[]`** — `codigo` (de `medicamentos`), `mg_por_tomada` (mg de **levodopa** nas associações; Prolopa 250 = 200 mg), `tomadas_dia` (1–24), `periodo` só para levodopa (`vigilia` | `noturna` | `resgate`), `descricao` e `dose_tomada_texto` (como aparecem no relatório). Opcionais: `tomadas_com_comt` (quantas tomadas desta levodopa saem junto com entacapona/tolcapona separadas; padrão: as da vigília, depois as noturnas enquanto houver dose do inibidor, e nunca o resgate) e `eficaz_updrs` (anticolinérgico).

Casos especiais: gel intestinal e foslevodopa SC já em uso → `mg_por_tomada` = total diário e `tomadas_dia` = 1; rotigotina → mg/24 h e 1 tomada; apomorfina SC → mg/dia e 1 tomada.

**`infusao`** — tudo opcional. `el` substitui o EL calculado (quando o médico já tem o número). `ataque_ml`: vazio = sugerido pela primeira dose; `"nao"` = sem ataque. `extra_ml`: uma das cinco da Tabela 7.

**`clinico`** — `null` em texto usa o padrão do modelo; `riscos: []` tira o parágrafo de riscos; `alternativas: null` lista o esquema atual com o resultado em amarelo.

**`medico`** — se ausente, vem do perfil salvo (`medico --salvar`).
