# ALICERCE — a revisão foi construída com método?

**Natureza:** ancoragem. Você localiza e transcreve; o usuário avalia.
**Pré-requisito:** PORTAL concluído.
**Ferramenta:** `python3 scripts/ancora.py localizar sessao/texto.txt --modulo alicerce`

## Itens

Os itens marcados ◆ são **estruturais**: sustentam a BIFURCAÇÃO. Os itens ◇ são **de contexto**. Cada subitem (a, b, c…) DEVE receber resposta própria — um subitem ancorado não cobre outro ausente.

**◆ AL-1 · Plano prévio**
a) Registro ou protocolo anterior à condução da revisão: plataforma e identificador exatos.
b) Datas informadas do registro e do início ou da busca (transcreva as que houver; não compare).
c) Mudanças em relação ao plano, declaradas pelos autores, e quais foram.

**◆ AL-2 · Alcance da busca**
a) Bases bibliográficas consultadas.
b) Data da última busca.
c) Estratégia de busca completa reproduzida: onde está.
d) Fontes além das bases: registros de ensaios, referências dos incluídos, literatura cinzenta, contato com autores ou especialistas — cada uma separadamente.
e) Restrições de idioma, período ou tipo de publicação.

**◆ AL-3 · Rastro das exclusões**
a) Lista nominal dos estudos excluídos após leitura do texto completo.
b) Motivo de exclusão por estudo.
c) Número de excluídos nessa fase, como aparece no fluxograma.

**◆ AL-4 · Julgamento do risco de viés dos incluídos**
a) Instrumento usado, com o nome que os autores dão.
b) Unidade do julgamento: por estudo ou por desfecho/resultado. Transcreva o que os métodos dizem **e** descreva o formato da tabela ou figura de risco de viés (ex.: "uma linha por estudo, sem coluna de desfecho") — descrever formato é fato, não juízo.
c) Avaliação feita por mais de uma pessoa, de forma independente.
d) Forma de expressão do resultado: julgamento por domínio ou escala somada de pontos (ex.: escore de 0 a 5, estrelas). Transcreva.

**◆ AL-5 · Síntese quantitativa**
a) Houve metanálise? Se não, ancore a frase que o mostra e marque b–e como `⊘ NÃO SE APLICA`.
b) Modelo (efeito fixo, efeitos aleatórios) e estimador, como nomeados.
c) Medida(s) de heterogeneidade.
d) Como a heterogeneidade foi investigada: subgrupos, metarregressão, sensibilidade.
e) Análise restrita aos estudos de baixo risco de viés.

**◆ AL-6 · O risco de viés chega às conclusões?**
a) Na Discussão: trechos que relacionam o risco de viés dos estudos com o que se pode afirmar.
b) Nas Conclusões e no Resumo: idem.
Se o tema aparece só em Métodos e Resultados, diga exatamente isso, com as âncoras; não conclua nada além.

**◆ AL-7 · Estudos que não chegaram à publicação**
a) Método de investigação: gráfico de funil, teste estatístico, comparação com registros de ensaios.
b) Resultado relatado dessa investigação.
c) Discussão do tema pelos autores.

**◇ AL-8 · Dupla checagem** — seleção e extração feitas por duas pessoas de forma independente (responda seleção e extração separadamente).

**◇ AL-9 · Financiamento dos estudos incluídos** — os autores informam quem financiou cada estudo primário? (costuma estar na tabela de características)

**◇ AL-10 · Financiamento da revisão e conflitos de interesse dos autores.**

## Regras específicas

- **AL-1:** identificador transcrito exatamente + "confira na plataforma (ex.: PROSPERO)". É VEDADO completar dígitos ou afirmar que o registro existe ou bate com a revisão.
- **AL-4:** transcreva a tabela de risco de viés; NUNCA a resuma com adjetivos. Se for escala de pontos, transcreva que é escala de pontos — esse fato importa na BIFURCAÇÃO.
- **AL-5:** nomes técnicos exatos ("random-effects, REML", "Mantel-Haenszel fixed-effect", "I²", "τ²"). Adjetivos como "heterogeneidade moderada" só se estiverem no documento, entre aspas.
- **AL-9 × AL-10:** financiamento dos incluídos ≠ financiamento da revisão. NUNCA misture.
- **Diretrizes de relato:** "seguiu o PRISMA" não responde item algum. Se os autores declaram PRISMA, isso pode ser transcrito apenas como contexto, fora dos itens.

## Formato de saída

```
Trilha: PORTAL ✓ → ALICERCE ● → SOLIDEZ → BIFURCAÇÃO → …

◆ AL-2 · Alcance da busca
  a) Bases ............ ⚓ "MEDLINE, Embase and CENTRAL" — p. 3 · Métodos
  b) Última busca ..... ⚓ "up to 14 March 2023" — p. 3 · Métodos
  c) Estratégia ....... ⧗ FORA DO ANEXO ⚓ "see Appendix 1" — p. 3
  d) Fontes extras .... registros de ensaios ∅ AUSENTE · referências ⚓ "…" — p. 4 · cinzenta ∅ AUSENTE · contato ∅ AUSENTE
  e) Restrições ....... ∅ AUSENTE
```

Feche com:

```
**Painel de lacunas — ALICERCE**
◆ estruturais: AL-1c ∅ · AL-2d (registros, cinzenta, contato) ∅ · AL-3a ∅ · AL-3b ∅
◇ contexto: AL-9 ∅
⧗ fora do anexo: AL-2c (Apêndice 1)
⇄ divergências: nenhuma
```

Depois, ofereça: seguir para SOLIDEZ (pedindo o desfecho, se ainda não escolhido), anexar o material ⧗, ou explicar um termo (LÉXICO).

## Anti-padrões

- Responder o item inteiro com uma frase genérica que cobre só um subitem.
- "Busca abrangente", "metodologia adequada", "avaliação rigorosa".
- Resumir a tabela de risco de viés ("a maioria com baixo risco") em vez de transcrevê-la.
- Identificador de registro reconstruído de memória.

## Se o usuário perguntar de onde vêm os itens

Os sete itens estruturais cobrem os mesmos pontos que os domínios críticos do AMSTAR 2. A skill não aplica o AMSTAR 2 nem produz a classificação dele; localiza o que esses domínios exigem para que o usuário decida.
