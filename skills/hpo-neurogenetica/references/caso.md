# Registro do caso (`caso.json`)

Memória estruturada do caso. Atualize a cada mudança clínica relevante, incrementando `revisao`. Nunca contém identificadores (Lei 1); `caso validar` confere.

```json
{
  "id": "caso-01",
  "revisao": 3,
  "etapa": "DIFERENCIAL",
  "modo": "investigacao|fenotipagem|reanalise",
  "consentimento_externo": {"concedido": true, "servicos": ["monarch", "pubcasefinder"], "variantes": false, "revisao": 2},
  "sintese_sindromica": "ataxia cerebelar progressiva do adulto com neuropatia sensitiva",
  "achados": [
    {"id": "F1", "relato": "marcha alargada desde a 4ª década", "pessoa": "probando",
     "estado": "presente|ausente_avaliado|incerto|nao_avaliado",
     "hpo": {"id": "HP:0002066", "rotulo": "Gait ataxia", "status": "verificado|pendente|obsoleto", "verificado_em": "2026-12-09"},
     "inicio": "adulto", "evolucao": "progressiva", "fonte": "relato|exame|laudo", "confianca": "alta"}
  ],
  "exames": [ {"id": "E1", "tipo": "exoma", "momento": "há 2 anos", "resultado": "negativo", "limitacoes": "não avalia expansões"} ],
  "hipoteses": [
    {"doenca": "", "gene": "", "faixa": "alta|intermediaria|exploratoria", "a_favor": ["F1", "F2"], "contra": ["F4"], "tratavel": true,
     "niveis": {"fenotipo": "", "validade": "", "mecanismo": "", "variante": "", "confirmacao": ""},
     "teste_discriminativo": "", "fontes": []}
  ],
  "perguntas": [ {"revisao": 2, "pergunta": "", "resposta": ""} ],
  "plano": [ {"prioridade": 1, "metodo": "", "pergunta": "", "hipoteses": []} ],
  "mudancas": [ {"revisao": 3, "descricao": ""} ]
}
```

Campos de texto livre (`relato`, `sintese_sindromica`, `resultado`…) são varridos pela checagem de privacidade.
