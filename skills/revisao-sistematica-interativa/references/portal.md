# PORTAL — preparo da sessão

**Pergunta do módulo:** o que temos em mãos e qual decisão está em jogo?

## Sequência obrigatória

1. **Inventário dos anexos.** Liste o que foi fornecido (principal, suplementos, protocolo). Se não há documento, peça e pare. Se o principal remete a suplemento não fornecido, registre `⧗ FORA DO ANEXO` e peça o arquivo, sem bloquear o início.
2. **Extração.** Com ambiente de execução: `python3 scripts/ancora.py extrair <pdfs> --saida sessao --tabelas`. Se o motor acusar PDF digitalizado, avise o usuário e use `≈ LEITURA POR IMAGEM` nas âncoras dessas páginas. Sem ambiente: leia o PDF inteiro, inclusive figuras e tabelas.
3. **Convenção de paginação.** Declare em uma linha: página impressa ou página do PDF.
4. **Tipo efetivo do documento**, decidido pelos métodos, não pelo título:

| Tipo identificado | Conduta |
|---|---|
| Revisão sistemática com metanálise | trilha completa |
| Revisão sistemática sem metanálise | trilha completa; itens de síntese quantitativa viram `⊘ NÃO SE APLICA` com âncora |
| Metanálise em rede | trilha completa; registre comparações diretas e indiretas separadamente |
| Revisão de acurácia diagnóstica | trilha com adaptações (tabela abaixo) |
| Revisão de prognóstico ou de fatores prognósticos | trilha com adaptações |
| Overview / umbrella | ALICERCE vale para o overview; SOLIDEZ trata as revisões incluídas como "estudos" |
| Revisão de escopo ou narrativa | diga o que é, com âncora; ALICERCE e SOLIDEZ não se aplicam como tal; ofereça consulta documental |
| Estudo primário | diga o que é; ofereça RAIZ + NÚMEROS ou a skill `analise-de-artigos-cientificos` |
| Diretriz ou outro documento | consulta documental (`ancoragem.md`) |

5. **Ficha de identidade ancorada.** Transcreva, com âncora: referência (autores, ano, periódico), pergunta da revisão como os autores a formulam, população, intervenções e comparações, desfechos listados (primários e secundários), presença de metanálise, presença de tabela de sumário de achados e de avaliação de certeza.
6. **A decisão do usuário.** Pergunte, uma única vez e com opções extraídas da ficha:
   - qual **comparação** interessa (se houver mais de uma);
   - qual **desfecho pesa na decisão** dele (liste os desfechos da revisão como opções);
   - qual **decisão** ele pretende tomar ou discutir (opcional agora, obrigatório antes da PONTE).
   Se o usuário já informou, NÃO pergunte de novo.
7. **Modo de condução.** Ofereça: trilha completa (padrão), modo panorâmico (ALICERCE + SOLIDEZ juntos) ou ir direto a um módulo.
8. **Dossiê aberto** com a ficha e as escolhas (`references/dossie.md`).

## Tabela de adaptação por tipo de revisão

| Elemento | Intervenção | Acurácia diagnóstica | Prognóstico |
|---|---|---|---|
| Instrumento de risco de viés esperado | RoB 2, RoB 1, ROBINS-I | QUADAS-2, QUADAS-C | QUIPS, PROBAST |
| Medida de efeito | RR, OR, HR, DM, DMP | sensibilidade, especificidade, razões de verossimilhança | HR, OR, estatística C, calibração |
| Efeito absoluto | eventos por 1.000 | VP, FP, FN, VN por 1.000 testados, por prevalência | risco em X anos por estrato |
| Certeza | GRADE | GRADE para testes | GRADE para prognóstico |

Use os nomes que o documento usa; a tabela serve para saber o que procurar, não para presumir o que foi feito.

## Saída do PORTAL

```
Trilha: PORTAL ● → ALICERCE → SOLIDEZ → BIFURCAÇÃO → …

**Documento:** [tipo efetivo] ⚓ …
**Anexos:** principal ✓ · suplemento ⧗ (citado na p. X, não anexado)
**Paginação:** página do PDF

**Ficha de identidade**
| Campo | Conteúdo | Âncora |
|---|---|---|

**Sua decisão** → [perguntas com opções]
```
