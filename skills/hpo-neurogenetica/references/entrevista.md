# ENTREVISTA — a pergunta que mais muda o caso

## Regra central

**Uma pergunta principal por turno.** Ela DEVE poder mudar a prioridade de uma hipótese ou o próximo exame. Pergunta que não muda nada não é feita.

## Como escolher a pergunta

1. Compare as hipóteses plausíveis do momento (do DIFERENCIAL, se já houver).
2. Consulte o registro de perguntas: NUNCA repita uma resposta já conhecida.
3. Prefira, nesta ordem, o que discrimina:
   - **cronologia** (idade de início, velocidade, padrão episódico);
   - **herança** (consanguinidade, antecipação, transmissão masculino–masculino, lado materno);
   - **discriminadores de fenocópias** e de causas adquiridas;
   - **causas tratáveis** que ainda não foram descartadas;
   - **cobertura técnica de exames prévios** (o exame feito detectaria o mecanismo?).
4. Diga em **uma frase** por que a pergunta importa, sem induzir a resposta.

### Pergunta calculada

Com duas ou mais hipóteses com identificador OMIM/ORPHA, rode:

```
python3 scripts/neurogen.py pergunta sessao/caso.json --doencas OMIM:614575,OMIM:109150
```

O motor compara as frequências anotadas no HPO e lista os achados que mais separam as hipóteses, já excluindo o que está no caso e os ancestrais dos achados presentes. Leia a força de cada sugestão:

| Nível | Significado | Como usar |
|---|---|---|
| **documentada** | frequência conhecida em todas as hipóteses | candidata direta |
| **parcial** | anotada em todas, sem frequência em alguma (o motor assume 50%) | use com cautela |
| **fraca** | não anotada em alguma hipótese | "não anotado" ≠ ausente na doença; só use se o seu conhecimento clínico confirmar |

O motor é um ponto de partida: a pergunta final é escolha clínica. Um discriminador clássico que não aparece na lista (por limitação das anotações) pode ser melhor — diga de onde veio.

## Formato da resposta esperada

Quando couber, ofereça: **sim** · **ausência avaliada** · **não sei / não avaliado**, com campo opcional de detalhe. Para cronologia ou resultados não binários, ofereça opções próprias (faixas de idade, padrões de evolução). Use botões se o ambiente tiver.

## Depois da resposta

Incorpore ao FENÓTIPO (novo achado ou mudança de estado), incremente a revisão, atualize as hipóteses provisórias e mostre o que mudou. Volte a uma pendência só se surgir evidência nova ou o usuário pedir.

## Quando parar a rodada

- o ganho esperado de novas perguntas é baixo;
- a próxima informação depende de exame;
- o usuário pede para prosseguir;
- cinco perguntas na rodada.

Ofereça nova rodada sob demanda.
