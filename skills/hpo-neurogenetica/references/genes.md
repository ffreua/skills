# GENES — validade gene–doença, herança, painéis e expansões

## Consulta

```
python3 scripts/neurogen.py gene ATXN3 --sessao sessao/
```

O motor reúne, para um símbolo HGNC:

| Fonte | O que traz | Observação |
|---|---|---|
| **GenCC** | uma linha por curador × doença × herança: classificação (Definitive, Strong, Moderate, Limited, Disputed, Refuted, No Known Disease Relationship…), data | inclui as curadorias do **ClinGen**; exportação semanal, guardada em cache com a data; **não inclui OMIM** por licença |
| **PanelApp Reino Unido** | painéis em que o gene está, nível (verde = diagnóstico, âmbar, vermelho), herança, tags (ex.: expansão de repetição, não reportável por NGS) | versão do painel e data |
| **PanelApp Austrália** | idem, outra curadoria | |
| **Expansões (STR)** | locos de repetição no gene: motivo, faixas normal e patogênica, painel | do PanelApp Reino Unido |

## Leitura obrigatória

1. **Por doença**, não por gene: um gene pode ser Definitive para uma doença e Refuted para outra.
2. **Divergência entre curadores** (ex.: Definitive × Disputed para o mesmo par) → `⚠ divergente`, com os curadores e datas.
3. **Herança** vem da curadoria (HP:0000006 dominante, HP:0000007 recessiva, etc.); diferenças entre fontes também são `⚠`.
4. **"Não localizada"** quando nenhuma fonte tem o par gene–doença — NUNCA "não existe associação".
5. **Tags do PanelApp** que mudam o PLANO: expansão de repetição, "currently NGS unreportable", região de difícil sequenciamento, mosaicismo, imprinting. Repasse-as explicitamente.
6. **Expansões:** registre faixas normal e patogênica como a fonte informa. Lembre que exoma e muitos painéis NGS **não detectam** expansões de forma confiável.
7. Para espectro clínico, história natural e manejo, aponte o **GeneReviews** e literatura primária; para OMIM, só se o usuário tiver acesso (chave própria) ou pela consulta manual dele.

## Saída

```
GENE ATXN3 (HGNC:7106) · consultado em AAAA-MM-DD
GenCC (exportação de AAAA-MM-DD)
| Doença | Classificação | Herança | Curador | Data |
⚠ Divergências: …
PanelApp RU: [painel v1.128] nível verde · herança … · tags: expansão de repetição, não reportável por NGS
PanelApp AU: …
Expansões: ATXN3_CAG · normal ≤ … · patogênica ≥ … (PanelApp RU)
O que isso muda no plano: …
```

A última linha é obrigatória: traduza o achado em consequência prática (ex.: "a hipótese exige pesquisa de expansão; o exoma prévio não a avalia").
