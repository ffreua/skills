# DOSSIÊ — o registro da sessão

O dossiê é a memória estruturada da trilha. Ele sustenta os painéis (`fontes`, `lacunas`, `dossiê`), alimenta PONTE e CÁTEDRA e permite retomar a sessão. Você DEVE atualizá-lo ao fim de cada módulo. Com ambiente de execução, mantenha-o em `sessao/dossie.json` e gere o relatório com:

```
python3 scripts/ancora.py dossie sessao/dossie.json --saida sessao/dossie.md
```

NUNCA grave dados identificáveis de paciente no dossiê.

## Esquema

```json
{
  "documento": {"referencia": "", "tipo": "", "anexos": [], "paginacao": "pdf|impressa", "leitura_por_imagem": false},
  "decisao_usuario": {"populacao": "", "intervencao": "", "comparacao": "", "desfecho": "", "decisao": ""},
  "alicerce": [ {"codigo": "AL-2", "titulo": "Alcance da busca", "estrutural": true,
                 "subitens": [ {"id": "a", "rotulo": "Bases", "status": "⚓", "trecho": "", "local": ""} ]} ],
  "solidez": {"desfecho": "",
              "itens": [ {"codigo": "SO-4", "rotulo": "", "status": "⚓", "trecho": "", "local": ""} ],
              "maior_peso": [ {"estudo": "", "peso": "", "risco_vies": "", "local": ""} ]},
  "bifurcacao": {"rota": "FIRME|COM RESSALVA|DESCIDA|INTERROMPIDA", "justificativa_usuario": "", "eixos_frageis_usuario": []},
  "magnitude": {"aviso_topo": "",
                "linhas": [ {"desfecho": "", "tipo": "paciente|dano|substituto", "estudos_participantes": "",
                             "absoluto": "", "relativo": "", "certeza": "", "motivos": "", "local": "", "conferencia": ""} ],
                "limites_declarados": [ {"trecho": "", "local": ""} ],
                "limites_registrados": [ "" ]},
  "raiz": [ {"estudo": "", "desenho": "", "matriz": "ECR",
             "itens": [ {"codigo": "RA-E2", "rotulo": "", "status": "∅", "trecho": "", "local": ""} ]} ],
  "numeros": [ {"alvo": "", "transcricao": "", "traducao": "", "fronteira": ""} ],
  "saidas": {"ponte": "", "catedra": ""}
}
```

`status` aceita apenas: `⚓`, `∅`, `⧗`, `⇄`, `⊘`, `∑`, `≈`.

## Painéis sob comando

- **`fontes`** — todas as âncoras, por módulo, na ordem da trilha.
- **`lacunas`** — todos os `∅`, `⧗` e `⇄`, separando ◆ estruturais de ◇ contexto.
- **`dossiê`** — o relatório completo.
