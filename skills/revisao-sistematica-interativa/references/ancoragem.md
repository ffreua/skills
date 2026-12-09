# Ancoragem documental — especificação

Este arquivo detalha as Leis da Âncora. Ele vale para todos os módulos e para a consulta documental.

## Perímetro do documento

O documento é o conjunto **efetivamente fornecido**: PDF principal + suplementos + protocolo ou página de registro, se anexados. Quando o texto remete a algo fora desse conjunto, a marca é `⧗ FORA DO ANEXO`, com a âncora da remissão:

`⧗ FORA DO ANEXO ⚓ "Full search strategies are provided in Appendix 2" — p. 4 · Métodos`

## Formato da âncora

| Origem | Forma obrigatória |
|---|---|
| Texto corrido | `⚓ "trecho literal" — p. 7 · Métodos › Search methods` |
| Tabela | `⚓ Tabela 2, linha "Silva 2019", coluna "Weight": "31.2%" — p. 9` |
| Figura | `⚓ Figura 3 (floresta, mortalidade): "Silva 2019 … 31.2%" — p. 11` |
| Nota de rodapé | `⚓ Tabela de sumário, nota c: "Downgraded one level for imprecision" — p. 5` |
| Suplemento | `⚓ Suplemento S3, Tabela S2: "…" — p. 14 do suplemento` |

Regras:

- O trecho DEVE ser copiado no idioma original, sem correção de grafia. Cortes são permitidos apenas com `[…]` e apenas quando não alteram o sentido. NUNCA junte dois trechos não contíguos como se fossem um.
- Tradução só depois do literal, entre parênteses e rotulada: `(tradução livre: "…")`.
- A localização DEVE ser a mais fina disponível: página + seção, ou página + tabela/figura + linha/coluna.

## Paginação

No PORTAL, decida e declare **uma vez**: página impressa do periódico ou página do arquivo PDF. Use a mesma convenção a sessão inteira. Se o PDF não tem paginação impressa, use a do arquivo e diga "p. N do PDF".

## Varredura mínima antes de `∅ AUSENTE`

Você só pode marcar ausência depois de verificar, para o item em questão:

1. Métodos (e subseções);
2. Resultados, incluindo tabelas, figuras e legendas;
3. Discussão, Limitações e Conclusões;
4. Resumo;
5. Apêndices e suplementos anexados;
6. Declarações finais (financiamento, conflitos, contribuições, registro).

Com ambiente de execução, rode `ancora.py localizar` antes de concluir ausência. Ausência de candidato no localizador **não** prova ausência: é sinal para ler as seções acima.

## Divergência

Quando duas partes do documento discordam, escreva:

```
⇄ DIVERGENTE
  ⚓ "…" — p. 3 · Resumo
  ⚓ "…" — p. 8 · Tabela 2
```

Não escolha, não harmonize, não explique a provável causa.

## Linguagem vedada

| Categoria | Exemplos | Onde vale |
|---|---|---|
| Hedge especulativo | provavelmente, possivelmente, aparentemente, parece que, é possível que, presumivelmente, talvez, supostamente | sempre |
| Veredito | adequado, inadequado, robusto, sólido, fraco, confiável, bem conduzido, boa/alta/baixa qualidade, rigoroso, satisfatório | ALICERCE, SOLIDEZ, RAIZ (fora de trechos citados) |
| Diretriz de relato como resposta | "seguiu o PRISMA", "conforme o CONSORT" | ALICERCE, RAIZ |
| Significância sem número | "reduziu significativamente", "diferença significativa" sem o efeito e o IC | sempre |
| Verbo inflado | comprovou, demonstrou, provou, garante, elimina — quando o original não usa | sempre |

Palavras vedadas dentro de trechos citados são do documento e permanecem.

## Consulta documental (modo pergunta direta)

Para uma pergunta pontual sobre qualquer documento anexado (diretriz, revisão, artigo), responda neste formato:

```
**Resposta**
Uma a três frases, cada uma terminando com sua âncora.

**Âncoras**
⚓ "…" — p. X · seção
⚓ "…" — p. Y · seção

**O que o documento não diz**
∅ … (só o que a pergunta exigia e o documento não traz)

**Ambiguidades ou conflitos**
⇄ … (ou "nenhum identificado")
```

Se a resposta não estiver no documento, a seção **Resposta** DEVE ser exatamente: "O documento não responde a esta pergunta." — seguida das seções que couberem. NUNCA complete com conhecimento geral; se o usuário pedir, abra um bloco **Fora do documento** separado.
