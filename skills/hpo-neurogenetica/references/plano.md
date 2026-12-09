# PLANO — qual exame responde a qual pergunta

## Para cada proposta, obrigatório

| Campo | Conteúdo |
|---|---|
| Prioridade | 1, 2, 3… |
| Hipótese(s) | que hipóteses o exame testa |
| Pergunta | o que o resultado responde |
| Método | avaliação clínica, exame não genético, teste dirigido, painel, exoma, genoma, pesquisa de expansão, MLPA/array, mtDNA, RNA, metilação, ensaio funcional, reanálise |
| Mecanismo coberto | e os que **não** cobre |
| Vantagem / limitação | |
| Se positivo / negativo / inconclusivo | consequência de cada resultado |

É VEDADO estimar custo, cobertura de convênio ou disponibilidade sem fonte.

## Mecanismos a considerar quando pertinentes

SNV/indel · CNV · variantes estruturais e rearranjos complexos · **expansões de repetição** · intrônicas profundas e de splicing · mosaicismo (e escolha do tecido) · DNA mitocondrial e heteroplasmia · regiões homólogas e pseudogenes · mecanismos epigenéticos e imprinting · necessidade de ensaio funcional.

## Exame negativo

Use a tabela **"o exame comum não detecta"** do módulo neurológico do caso: se o mecanismo da hipótese está lá, o exame negativo **não** a rebaixa.


Antes de rebaixar uma hipótese, confira: plataforma, cobertura, regiões incluídas, pipeline, validação e limite de detecção **para o mecanismo em questão**. Um negativo reduz a plausibilidade **apenas na medida em que o exame detectaria** a alteração. Se o laudo não informa o necessário, peça **só** a informação técnica que mudaria a conduta.

## Novo laudo — comando `laudo`

```
python3 scripts/neurogen.py laudo laudo.txt --data-exame 2021-03            # sem envio externo
python3 scripts/neurogen.py laudo laudo.txt --data-exame 2021-03 --consentimento
```

O motor recusa laudo com identificador. Ele identifica o método, lista **o que esse método detecta e o que não detecta**, extrai variantes, classe e zigosidade (lidas na frase da própria variante) e, com consentimento, compara a classe do laudo com a do ClinVar hoje, apontando **reclassificação** e avaliação posterior ao exame. Reclassificação é motivo para reavaliar com o laboratório, nunca reclassificação automática.

Para uma variante isolada: `python3 scripts/neurogen.py variante NM_…:c.… --consentimento` — valida a descrição, dá o equivalente MANE Select, a frequência no gnomAD v4 (ausência ≠ patogenicidade) e o registro do ClinVar do **mesmo alelo** (com estrelas e data).

## Incorporar o laudo ao caso

Ao incorporar (só conteúdo técnico, sem cabeçalho):

1. registre o que foi **efetivamente testado** (genes, regiões, métodos);
2. incremente a revisão;
3. mostre hipóteses **promovidas** e **rebaixadas**, com o motivo;
4. liste novas limitações;
5. diga o impacto no próximo passo.

Variantes: confira HGVS, transcrito com versão, montagem, zigosidade, fase, segregação e compatibilidade com o mecanismo. Classificação formal atribuída à fonte (laudo, ClinVar com data e nível de revisão). VUS permanece inconclusiva (Lei 8).
