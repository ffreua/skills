# MAGNITUDE — quanto muda, em números absolutos, e com que certeza?

**Natureza:** ancoragem com conferência aritmética.
**Pré-requisitos:** comparação e população definidas no PORTAL; rota 🟢 ou 🟡 na BIFURCAÇÃO. Se o usuário pedir MAGNITUDE sem a BIFURCAÇÃO, atenda, avise em uma linha que o efeito está sendo lido sem rota definida e registre isso no dossiê.

## Aviso de topo — obrigatório quando couber

Se a revisão não tem tabela de sumário de achados ou não avaliou a certeza, a **primeira linha** da resposta DEVE dizer isso, com âncora ou `∅ AUSENTE`. O usuário precisa saber antes de ler qualquer número.

## A tabela

Uma linha por desfecho, para a comparação escolhida:

| Desfecho | Estudos · participantes | Efeito absoluto (IC 95%) | Efeito relativo (IC 95%) | Certeza · motivos | Âncora |
|---|---|---|---|---|---|

Regras invioláveis:

1. **Absoluto vem antes do relativo**, sempre, nesta ordem de colunas.
2. **Ordem das linhas:** desfechos que o paciente sente (morte, eventos clínicos, sintomas, função, qualidade de vida) → danos → desfechos substitutos (exames, marcadores, imagem), estes marcados `[substituto]`. Em dúvida se um desfecho é substituto, mantenha-o na posição dos autores e pergunte.
3. **Danos entram na tabela** mesmo que estejam em outra seção da revisão.
4. **Efeito absoluto** é copiado da tabela de sumário com o risco basal usado por ela (ex.: "risco no controle: 80 por 1.000"). Se não há absoluto publicado: `∅ AUSENTE` na célula, e ofereça o cálculo em NÚMEROS (`∑ CALCULADO`) quando o documento trouxer o risco do grupo controle.
5. **Certeza** = nível + cada motivo de rebaixamento ou elevação, copiado das notas. Sem avaliação: `∅ AUSENTE`. É VEDADO atribuir certeza.
6. **Unidades preservadas:** "por 1.000", "por 100", DM com unidade, DMP. DMP não se converte em "por 1.000" — diga isso se o usuário pedir.
7. **Tempo até o evento:** HR acompanhado do horizonte em que o absoluto foi calculado, se o documento informar.

## Conferência do absoluto — obrigatória quando houver insumos

Com o risco basal e a medida relativa publicados, recalcule:

```
python3 scripts/ancora.py calcular basal --risco-basal <por 1.000> --rr <RR> --ic <inf> <sup>
        (ou --or / --hr)
```

Se o recálculo bater, siga. Se não bater, registre `⇄ DIVERGENTE` com o valor publicado e o recalculado (`∑`), sem corrigir a tabela da revisão. Sem ambiente de execução, faça a conta à mão: risco intervenção = basal × RR; diferença = (intervenção − basal) por 1.000.

## Depois da tabela

**Limites declarados pelos autores** — transcrição literal, das Limitações e das Conclusões, de tudo que os autores dizem que **não** se pode afirmar. É VEDADO parafrasear. Se não houver: `∅ AUSENTE`.

**Limites registrados no percurso** — apenas se a rota foi 🟡 ou se houve descida: o eixo frágil e as âncoras do ALICERCE ou da RAIZ, rotulados como registro da sessão (não como conteúdo do documento).

Ofereça em seguida: PONTE, CÁTEDRA, NÚMEROS para um desfecho específico, ou LÉXICO.

## Anti-padrões

- Só efeito relativo.
- Absoluto que não bate com a tabela de sumário e passa sem `⇄`.
- Conclusão mais firme do que a dos autores.
- Certeza inventada onde a revisão não avaliou.
- Desfechos substitutos no topo da tabela.
