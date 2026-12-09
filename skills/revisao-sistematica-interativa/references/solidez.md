# SOLIDEZ — os estudos que sustentam o desfecho resistem à inspeção?

**Natureza:** ancoragem, com contagens conferíveis.
**Pré-requisitos:** desfecho escolhido pelo usuário (se não houver, liste os desfechos da revisão com âncora e pergunte — NUNCA escolha por ele) e, de preferência, ALICERCE concluído.
**Ferramenta:** `python3 scripts/ancora.py localizar sessao/texto.txt --modulo solidez`
**Escopo:** apenas a revisão e os anexos. Um desfecho por vez.

## Itens

**SO-1 · Mapa de risco de viés do desfecho**
Monte a tabela **por estudo**, a partir da figura ou tabela de risco de viés, restrita aos estudos que entram na análise deste desfecho (a lista vem da floresta ou da tabela de análise do desfecho, não da lista geral de incluídos):

| Estudo (1º autor, ano) | Julgamento global | Domínios com risco alto / preocupações | Âncora |
|---|---|---|---|

Em seguida, a contagem por categoria **do instrumento usado**:
- RoB 2: baixo · algumas preocupações · alto
- ROBINS-I: baixo · moderado · sério · crítico · sem informação
- RoB 1: se não houver julgamento global, conte por domínio e escreva "a revisão não atribui julgamento global"
- QUADAS-2: por domínio, risco de viés e aplicabilidade separados

Contagens são derivadas e DEVEM levar a marca `∑`. Em seguida, a frequência de problemas por domínio (geração da sequência, ocultação da alocação, mascaramento, perdas, relato seletivo, confusão, aferição do desfecho), em ordem decrescente, como contagem.

**Conferência obrigatória:** a soma das categorias DEVE igualar o número de estudos na floresta do desfecho. Se não igualar, registre `⇄ DIVERGENTE` com as duas âncoras e mostre a diferença.

**SO-2 · Quem carrega o resultado**
Na floresta do desfecho, os 2 ou 3 estudos de maior peso: primeiro autor, ano, peso em % copiado da coluna de peso, e o julgamento de risco de viés de cada um (da SO-1). Se há pesos para dois modelos, use os do modelo principal declarado e diga qual. Se a figura não traz pesos: `∅ AUSENTE` — é VEDADO estimar pelo tamanho do quadrado ou pelo n.
Esses estudos são os **candidatos à RAIZ**; registre-os no dossiê.

**SO-3 · Teste de estresse**
Resultado principal e resultado da análise restrita aos estudos de baixo risco de viés, **lado a lado**: medida, IC, número de estudos, âncora de cada um. Outras análises de sensibilidade (exclusão de um estudo, de estudos com alto risco) podem entrar, rotuladas pelo que foi restringido. É VEDADO resumir com "o efeito se manteve" ou "o efeito se perdeu" — os números falam.

**SO-4 · Certeza declarada**
Da tabela de sumário de achados ou equivalente: nível de certeza do desfecho e **cada** motivo de rebaixamento ou elevação, copiado da nota de rodapé. Responda explicitamente: "o risco de viés está entre os motivos?" — com a âncora da nota. Sem avaliação de certeza: `∅ AUSENTE`.

**SO-5 · Autocrítica dos autores**
Trechos das Limitações (e da Discussão) sobre a qualidade ou o risco de viés dos estudos incluídos, transcritos.

## Formato de saída

```
Trilha: … → ALICERCE ✓ → SOLIDEZ ● → BIFURCAÇÃO → …
Desfecho: [nome como na revisão] ⚓ …

SO-1 · Mapa de risco de viés
[tabela por estudo]
∑ Contagem (RoB 2; estudos na floresta ⚓ Fig. 4, p. 12): baixo 3 · algumas preocupações 4 · alto 2 · soma 9 ✓
∑ Domínios mais frequentes: D2 desvios (5) · D4 aferição (3) · …

SO-2 · Quem carrega o resultado
| Estudo | Peso | Risco de viés (SO-1) | Âncora |

SO-3 · Teste de estresse
| Análise | Estudos | Medida (IC 95%) | Âncora |

SO-4 · Certeza declarada
SO-5 · Autocrítica dos autores
```

Feche com o **Painel de lacunas — SOLIDEZ** e siga para a BIFURCAÇÃO. Ofereça também `solidez para [outro desfecho]`.

## Anti-padrões

- "A maioria dos estudos tinha boa qualidade" — sem número e com veredito.
- Peso estimado ou inventado.
- Risco de viés atribuído a estudo que não consta na tabela de risco de viés.
- Estudos de outro desfecho misturados na contagem.
- Contagem cuja soma não fecha, sem `⇄`.
