# Fontes, APIs e armadilhas

Endpoints usados por `neurogen.py`. Todos públicos e sem chave. Respostas verificadas em dezembro de 2026; se uma API mudar, o motor falha com mensagem clara e o `autoteste` continua validando os analisadores.

| Fonte | Endpoint | Uso | Armadilha |
|---|---|---|---|
| HPO (JAX) | `https://ontology.jax.org/api/hp/terms/{HP:…}` | verificar termo | **ID obsoleto ou fundido devolve o termo substituto sem aviso**: o motor compara o ID pedido com o devolvido e marca `⊘` |
| HPO (JAX) | `https://ontology.jax.org/api/hp/search?q=…&limit=…` | buscar candidatos | busca em inglês; resultados por relevância textual, não clínica |
| Monarch v3 | `https://api-v3.monarchinitiative.org/v3/api/semsim/search/{HP,HP,…}/{Human Diseases\|Human Genes}?limit=` | ranquear por similaridade | escore não é probabilidade; não usa ausências; limite máximo 50; **traz infecções e agrupamentos** — o motor filtra por subsets e registro OMIM |
| Monarch v3 | `…/v3/api/entity/{MONDO:…}` | genes causais e herança de uma doença | |
| PubCaseFinder | `https://pubcasefinder.dbcls.jp/api/get_ranked_list?target=omim\|orphanet\|gene&format=json&hpo_id=…` | segundo motor de ranqueamento (**opcional**) | em dezembro de 2026 o site inteiro estava fora do ar ou inacessível no teste real; o motor tenta uma vez, por até 20 s, e segue sem ele |
| GenCC | `https://thegencc.org/download/action/submissions-export-tsv?format=new` | validade gene–doença por curador (inclui ClinGen) | arquivo grande, atualizado semanalmente: fica em cache com data; **sem OMIM** |
| PanelApp RU | `https://panelapp.genomicsengland.co.uk/api/v1/genes/{SÍMBOLO}/` e `/api/v1/strs/` | painéis, nível, herança, tags, expansões | nível 3 = verde, 2 = âmbar, 1 = vermelho; o filtro por gene em `/strs/` não funciona, o motor percorre a lista |
| PanelApp AU | `https://panelapp-aus.org/api/v1/genes/{SÍMBOLO}/` | segunda curadoria de painéis | |

| VariantValidator | `https://rest.variantvalidator.org/VariantValidator/variantvalidator/GRCh38/{HGVS}/mane_select` | validar HGVS, coordenadas GRCh38, MANE | descrição com nucleotídeo de referência errado volta com `flag: warning`; o motor descarta as mensagens de sintaxe do LOVD e mostra o erro real |
| ClinVar (E-utilities) | `esearch` por `{chr}[chr] AND {pos}[chrpos38]` + `esummary` | classificação atual, estrelas, data de avaliação | a busca por posição traz **outros alelos** da mesma posição: o motor fica só com o alelo certo pelo SPDI canônico; a busca por texto HGVS não funciona |
| gnomAD | `POST https://gnomad.broadinstitute.org/api` (GraphQL, `gnomad_r4`) | frequência em exomas e genomas, homozigotos, FAF95 | "Variant not found" = ausente na base, não erro; ausência não prova patogenicidade |
| HPO anotações (JAX) | `https://ontology.jax.org/api/network/annotation/{OMIM:…}` | achados de cada doença com frequência (n/m, %, termos de frequência) | anotações incompletas: "não anotado" ≠ ausente |
| HPO ancestrais (JAX) | `https://ontology.jax.org/api/hp/terms/{HP:…}/ancestors` | não perguntar o que já está implícito no caso | |

## Fora do motor (consulta manual ou do agente)

- **GeneReviews** (NCBI Bookshelf): espectro clínico, manejo, diagnóstico.
- **Ensembl VEP**, preditores in silico, SpliceAI: consequência detalhada (fora do motor; preditor isolado nunca confirma causalidade).
- **OMIM**: exige chave e proíbe raspagem; só com acesso próprio do usuário.
- **Orphanet**: nomenclatura e prevalência.

## Raspagem

NÃO raspe páginas. Todas as fontes úteis têm API ou download oficial. Raspagem quebra sem aviso, pode violar termos de uso e não registra versão.

## Cache e proveniência

- Cache em `~/.cache/neurogen` (ou `--cache`). O GenCC é renovado se tiver mais de 7 dias (`--atualizar` força).
- Cada consulta acrescenta uma linha a `<sessao>/proveniencia.jsonl`: data e hora, fonte, URL (sem dado do caso além dos HPO consentidos), estado e resumo do retorno.
