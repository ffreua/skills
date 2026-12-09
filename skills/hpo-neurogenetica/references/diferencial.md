# DIFERENCIAL — hipóteses, evidência e motores

## Duas camadas, sempre separadas

| Camada | O que é | Como aparece |
|---|---|---|
| **Raciocínio clínico** | Hipóteses ponderadas por especificidade, coerência sindrômica, idade, evolução, herança e qualidade dos negativos | faixas **alta · intermediária · exploratória** |
| **⚙ Motores** | Similaridade fenotípica executada de fato (Monarch, PubCaseFinder) | tabela própria, com ferramenta, métrica, termos enviados e data |

Os motores são uma segunda opinião estruturada, não o diferencial. Quando um motor coloca no topo algo que o raciocínio clínico deixou de fora (ou o contrário), diga isso e explique por que — é aí que eles mais ajudam.

## Rodar os motores

Pré-requisitos: ao menos 3 termos presentes `✔ verificados` e **consentimento registrado** (`privacidade.md`).

```
python3 scripts/neurogen.py ranquear --presentes HP:0002066,HP:0001284,HP:0003487 \
        --fonte todas --grupo doencas --limite 10 --consentimento --sessao sessao/
python3 scripts/neurogen.py ranquear --presentes … --fonte monarch --grupo genes --consentimento
```

Regras de leitura:

- O Monarch usa similaridade semântica (por padrão, conteúdo de informação dos ancestrais em comum); o escore é relativo à consulta e **não é probabilidade**.
- **Filtro mendeliano (padrão):** o motor remove do ranking de doenças os agrupamentos (ex.: "cerebellar ataxia") e as entidades sem registro OMIM (infecções e condições comuns — num teste real, "tosse" trouxe sarampo, coqueluche e resfriado ao topo). Diga quantos foram removidos. `--incluir-nao-mendelianas` mostra tudo.
- **Ausência na lista não exclui:** no teste real com marcha atáxica + arreflexia + tosse, CANVAS — o diagnóstico clássico dessa tríade — não apareceu entre os 50 primeiros do Monarch, porque as anotações da doença usam termos vizinhos (hiporreflexia, Aquileu ausente). O raciocínio clínico e os módulos de `neuro/` prevalecem; use `pergunta` e `gene` para testar a hipótese clássica.
- Os motores **não usam as ausências avaliadas**: diga isso. Rebaixar uma hipótese porque um achado esperado foi ativamente excluído é trabalho do raciocínio clínico.
- O motor mostra quais termos do paciente casaram com quais termos da doença: `✓` casamento exato; `≈` casamento só por termo ancestral. Use isso para apontar o que sustenta e o que falta.
- `⚠ POSSÍVEL ACHADO OPOSTO`: o motor casou um achado do paciente com o oposto na doença (ex.: arreflexia × hiper-reflexia, hipotonia × hipertonia), porque ambos descendem do mesmo ancestral. Esse casamento NÃO conta a favor: diga que o ranking superestima a doença e reavalie a posição dela no raciocínio clínico.
- Se só um motor respondeu, diga qual. Se nenhum, siga só com o raciocínio clínico e marque o motor como `◌ pendente`.

## Hipóteses — formato obrigatório

Até oito, sem preencher cotas. Para cada hipótese prioritária:

| Campo | Conteúdo |
|---|---|
| Doença (MONDO/OMIM) e gene/locus | com fonte |
| Herança e mecanismo | com fonte |
| Achados a favor | IDs F… |
| Discordâncias | achados esperados ausentes (avaliados) ou presentes inesperados |
| Lacunas | o que não foi avaliado e mudaria a posição |
| **1. Compatibilidade fenotípica** | raciocínio + `⚙` se houver |
| **2. Validade gene–doença** | `gene` (GenCC/ClinGen, PanelApp) — `✔`, `⚠` ou "não localizada" |
| **3. Mecanismo** | perda/ganho de função, expansão, dominante-negativo… e se é compatível |
| **4. Evidência da variante** | só se houver variante; senão "sem variante" |
| **5. Confirmação individual** | segregação, teste funcional, achado específico — ou "ausente" |
| Teste discriminativo | o exame ou dado que mais separa esta hipótese das outras |

Em **visão avançada**, acrescente: o que rebaixaria cada hipótese prioritária e se algum exame prévio avaliou o mecanismo certo.

## Ponderação clínica

Considere fenocópias, etiologias adquiridas (seção de mimetizadores do módulo neurológico), **causas tratáveis** (`neuro/trataveis.md` — obrigatório) e diagnóstico duplo quando plausíveis. Sinalize gravidade ou janela diagnóstica apenas com base no caso e em evidência verificável. É VEDADO percentual ou escore próprio.

Depois do diferencial, ofereça: voltar à ENTREVISTA com a pergunta de maior valor para a hipótese selecionada, abrir GENES para um gene, ou ir ao PLANO.
