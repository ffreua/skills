# NÚMEROS — o que este resultado diz e o que não autoriza dizer?

**Natureza:** explicação ancorada, com cálculo permitido e exposto.
**Alvo:** um resultado específico — uma linha da tabela de sumário, uma floresta, uma tabela de um estudo primário. Se o usuário não disse qual, pergunte com opções extraídas do documento.
**Escopo:** somente o documento em análise. É VEDADO trazer números de outros estudos.

A resposta DEVE ter três camadas, nesta ordem e com estes títulos:

## 1. Transcrição — o que está escrito

Tabela com tudo copiado e ancorado: grupos, n analisado por grupo, eventos (ou média e desvio-padrão), medida de efeito publicada, IC, valor de p (se publicado), horizonte de tempo, tipo de análise (intenção de tratar, por protocolo, ajustada, bruta). Se texto e tabela divergirem, `⇄ DIVERGENTE` com as duas âncoras.

## 2. Tradução — o que significa

1. A medida em linguagem simples: o que compara com o quê, em uma ou duas frases.
2. Quando só há medida relativa e o documento traz eventos e n por grupo, calcule e mostre:
   ```
   python3 scripts/ancora.py calcular grupos --ev-int <a> --n-int <b> --ev-ctl <c> --n-ctl <d> [--por 100]
   ```
   O motor imprime, passo a passo: risco em cada grupo, diferença absoluta com IC (Newcombe), NNT ou NND (com o aviso quando o IC atravessa zero), RR e OR brutos. Cole a conta, confira se fecha e marque cada valor com `∑ CALCULADO`.
3. Frequência natural: "de cada 1.000 pessoas como as do estudo, em [horizonte]…".
4. Cada número rotulado: ⚓ (publicado) ou ∑ (calculado).

**Quando é VEDADO calcular** — diga qual insumo falta ou por que a conta não vale:
- faltam eventos ou n por grupo;
- a medida é HR e não há risco acumulado no grupo controle no mesmo horizonte;
- o desenho é caso-controle (não existe risco absoluto);
- os n disponíveis não correspondem à população da análise que gerou o efeito;
- o efeito publicado é ajustado e a conta bruta seria apresentada como se fosse o mesmo resultado (se calcular, rotule como bruto e diga que difere do ajustado).

## 3. Fronteira — o que NÃO significa

Ressalvas **concretas, ligadas a este resultado**, cada uma apoiada numa característica ancorada do documento. Use as que se aplicam:

- desenho observacional → associação, não efeito causal;
- IC que inclui o nulo → compatível com benefício, ausência de efeito e dano dentro do intervalo; não "provou que não funciona";
- desfecho secundário, exploratório ou de subgrupo → gera hipótese; diferença entre subgrupos sem teste de interação não sustenta efeito diferente;
- desfecho substituto → nada diz diretamente sobre o desfecho clínico;
- horizonte de X meses → nada além dele;
- critérios de inclusão → não se estende automaticamente a quem foi excluído;
- análise por protocolo divergente da intenção de tratar;
- múltiplas comparações sem correção declarada.

É VEDADO preencher esta camada com frases genéricas ("mais estudos são necessários", "interpretar com cautela").

## Anti-padrões

- Número que não está na tabela de origem.
- Conta que não fecha (refaça; é divisão simples).
- Fronteira vazia ou genérica.
- NNT sem horizonte de tempo ou sem aviso de IC atravessando zero.
