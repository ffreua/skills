# RAIZ — o que o estudo de maior peso fez de fato?

**Natureza:** ancoragem no estudo primário. Você localiza e transcreve; o usuário avalia.
**Gatilho principal:** rota 🟠 DESCIDA (ou 🔴, com primários trazidos pelo usuário). Alvos: os estudos da SO-2.
**Pré-requisito inegociável:** o PDF do próprio estudo primário. Peça pelo nome como aparece na revisão (primeiro autor, ano, título se houver). É VEDADO preencher a matriz com o que a revisão diz sobre o estudo — isso seria reler a revisão, não descer à raiz.
**Ferramenta:** `python3 scripts/ancora.py extrair <primario.pdf> --saida raiz_<autor>` e `localizar raiz_<autor>/texto.txt --modulo raiz --matriz <desenho>`
**Marca de ausência:** `∅ AUSENTE` (o artigo não informa).

## Escolha da matriz

1. Identifique o desenho pelos **métodos**, não pelo título, e diga qual é com âncora.
2. Aplique a matriz correspondente. Se o usuário tiver roteiro próprio (uma lista de itens), use o dele, item a item, na ordem dele.
3. Ensaios por conglomerados e de não inferioridade recebem a matriz ECR **mais** o complemento correspondente.

### Matriz ECR — ensaio clínico randomizado

| Código | Item |
|---|---|
| RA-E1 | Geração da sequência aleatória: método descrito |
| RA-E2 | Ocultação da alocação: mecanismo que impedia quem incluía participantes de antever o grupo seguinte |
| RA-E3 | Comparabilidade no início: tabela de características basais e diferenças apontadas pelos próprios autores |
| RA-E4 | Mascaramento — três respostas separadas: participantes; quem administrou a intervenção; quem aferiu os desfechos |
| RA-E5 | Fidelidade à intervenção e população analisada: desvios, trocas de braço, adesão; tipo de análise (intenção de tratar, modificada, por protocolo) |
| RA-E6 | Perdas: número e motivos, por braço |
| RA-E7 | Aferição do desfecho: instrumento, momento e se foi idêntica entre os braços |
| RA-E8 | Plano prévio: identificador do registro (literal) e desfechos declarados como pré-especificados × desfechos relatados |
| RA-E9 | Financiamento e conflitos de interesse |

### Complemento — conglomerados

| Código | Item |
|---|---|
| RA-G1 | Unidade randomizada (serviço, escola, comunidade) e número de unidades por braço |
| RA-G2 | Recrutamento dos indivíduos antes ou depois da randomização das unidades |
| RA-G3 | Tratamento do agrupamento na análise (correlação intraconglomerado, modelo multinível) |

### Complemento — não inferioridade ou equivalência

| Código | Item |
|---|---|
| RA-N1 | Margem: valor, momento em que foi definida e justificativa apresentada |
| RA-N2 | Resultados nas duas populações de análise (intenção de tratar e por protocolo) |
| RA-N3 | Comparador: dose e esquema, e referência que os autores usam para sustentá-lo |

### Matriz COORTE

| Código | Item |
|---|---|
| RA-C1 | Origem dos participantes e processo de seleção |
| RA-C2 | Aferição da exposição: como, quando e com que fonte |
| RA-C3 | Confundidores tratados: quais e por qual método (ajuste, pareamento, escore de propensão) |
| RA-C4 | Confundidores reconhecidos pelos autores como não medidos ou não ajustados |
| RA-C5 | Aferição do desfecho e se quem aferiu conhecia a exposição |
| RA-C6 | Perdas e dados faltantes por grupo de exposição, e como foram tratados |
| RA-C7 | Duração do seguimento |
| RA-C8 | Análises de sensibilidade e o que mudou com elas |
| RA-C9 | Financiamento e conflitos de interesse |

### Matriz CASO-CONTROLE

| Código | Item |
|---|---|
| RA-K1 | Definição dos casos e fonte de onde vieram |
| RA-K2 | Seleção dos controles e população de origem |
| RA-K3 | Pareamento: se houve e por quais variáveis |
| RA-K4 | Aferição da exposição e se foi idêntica em casos e controles |
| RA-K5 | Se quem aferiu a exposição sabia quem era caso |
| RA-K6 | Confundidores tratados e método |
| RA-K7 | Confundidores reconhecidos como não tratados |
| RA-K8 | Taxas de participação de casos e de controles |
| RA-K9 | Financiamento e conflitos de interesse |

### Matriz ACURÁCIA DIAGNÓSTICA

| Código | Item |
|---|---|
| RA-D1 | Forma de inclusão (consecutiva, aleatória, a partir de casos e controles) |
| RA-D2 | Exclusões após a inclusão e seus motivos |
| RA-D3 | Execução do teste índice e limiar: definido antes ou depois de ver os dados |
| RA-D4 | Se quem interpretou o teste índice conhecia o padrão de referência (e vice-versa) |
| RA-D5 | Padrão de referência e se todos o receberam |
| RA-D6 | Intervalo entre teste índice e padrão de referência |
| RA-D7 | Resultados indeterminados ou não interpretáveis e destino deles na análise |
| RA-D8 | Financiamento e conflitos de interesse |

## Formato de saída

```
Trilha: … → BIFURCAÇÃO 🟠 → RAIZ ● (1 de 2: Silva 2019) → …
Desenho: ECR paralelo ⚓ "…" — p. 2 · Métodos

RA-E1 · Geração da sequência .... ⚓ "…" — p. 3
RA-E2 · Ocultação da alocação ... ∅ AUSENTE
RA-E4 · Mascaramento
   participantes ................ ⚓ "…" — p. 3
   quem administrou ............. ∅ AUSENTE
   quem aferiu desfechos ........ ⚓ "…" — p. 4
RA-E8 · Plano prévio ............ ⚓ "NCT01234567" — p. 1 · confira em ClinicalTrials.gov
```

Para RA-E8, compare pré-especificado × relatado **somente** se a página do registro tiver sido anexada; caso contrário, transcreva o que o artigo declara e marque a comparação como `⧗ FORA DO ANEXO`.

Feche com o **Painel de lacunas — RAIZ (estudo)**. Ofereça: próximo estudo da SO-2, NÚMEROS para um resultado deste estudo, ou retorno à BIFURCAÇÃO.

## Síntese da descida

Depois do último estudo-alvo, monte, sem veredito:

| Item | Silva 2019 | Souza 2020 |
|---|---|---|
| RA-E2 ocultação | ∅ | ⚓ p. 4 |
| RA-E4 aferidores | ⚓ p. 4 | ∅ |

Seguido de: "∑ Peso conjunto destes estudos na floresta: X% + Y% = Z% (pesos ⚓ SO-2)" e da pergunta ao usuário sobre a rota (de volta à BIFURCAÇÃO).

## Anti-padrões

- Nota, escore ou conclusão sobre o estudo sem pedido.
- "Provavelmente foi mascarado" onde o artigo cala.
- Trecho que não existe no PDF do primário (rode `auditar`).
- Itens da matriz preenchidos com a descrição que a revisão faz do estudo.
