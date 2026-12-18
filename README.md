# Skills — Fernando Freua

Coleção de skills para agentes de IA (Claude Code, Claude.ai, Cursor, Codex, OpenCode e outros), com foco em medicina baseada em evidências, neurologia e comunicação científica em português brasileiro.

## Skills disponíveis

| Skill | O que faz |
|---|---|
| [`analise-de-artigos-cientificos`](skills/analise-de-artigos-cientificos) | Interpretação crítica e interativa de artigos científicos da saúde: identifica o delineamento, extrai resultados com rastreabilidade, avalia magnitude, incerteza, vieses e relevância clínica, e entrega uma interface interativa em 4 etapas. |
| [`revisao-sistematica-interativa`](skills/revisao-sistematica-interativa) | Leitura ancorada e interativa de revisões sistemáticas e metanálises: a IA localiza e transcreve com página, você julga. Percorre método, solidez da evidência, rota de decisão, efeitos absolutos e estudo primário de maior peso, e fecha com a conversa com o paciente e a síntese para a equipe. |
| [`foslevodopa-calculo-relatorio`](skills/foslevodopa-calculo-relatorio) | Doença de Parkinson: da prescrição em texto livre à LEDD (Jost 2023), ao EL da bula e à infusão de foslevodopa/foscarbidopa (VYALEV®) — taxas, dose de ataque e extra, frascos e caixas, com os avisos da bula —, painel interativo offline e relatório para a operadora no modelo do autor, com o nome do paciente em branco (LGPD). |
| [`hpo-neurogenetica`](skills/hpo-neurogenetica) | Investigação neurogenética interativa com HPO verificado na fonte, entrevista adaptativa, motores de similaridade fenotípica (com consentimento), validade gene–doença, painéis e expansões de repetição, plano molecular e Phenopacket. Só casos desidentificados. |

## Instalação

Requer Node.js 22.20 ou superior.

Ver as skills da coleção:

```bash
npx skills add ffreua/skills --list
```

Instalar uma skill específica:

```bash
npx skills add ffreua/skills --skill analise-de-artigos-cientificos
```

Instalar direto no Claude Code, disponível em todos os projetos:

```bash
npx skills add ffreua/skills --skill analise-de-artigos-cientificos -a claude-code -g -y
```

Sem `--skill`, o instalador mostra a lista e pergunta quais instalar.

Atualizar as skills já instaladas:

```bash
npx skills update
```

### Download direto e compartilhamento

Os pacotes `.skill` de cada skill ficam na pasta [`dist/`](dist) e na página de [Releases](../../releases). Para indicar a alguém, basta o link do repositório e o comando de instalação, ou o pedido em linguagem natural ao agente:

> "Instale a skill *nome-da-skill* do repositório ffreua/skills usando npx skills, globalmente e para todos os agentes."

### Claude.ai (web e app)

O `npx skills` instala em agentes de linha de comando e IDEs. Para usar no Claude.ai, baixe o arquivo `.skill` (em [`dist/`](dist) ou em [Releases](../../releases)) e envie em **Configurações → Capacidades → Skills**.

## analise-de-artigos-cientificos

A partir de um artigo (PDF, DOI ou link), a skill:

- identifica o **delineamento efetivo** do estudo (ECR, coorte, caso-controle, transversal, acurácia diagnóstica, revisão sistemática, metanálise, prognóstico, descritivo…);
- extrai os resultados com **rastreabilidade** (cada número ligado a página, tabela ou figura, e classificado como Publicado, Calculado, Interpretado ou Não disponível);
- avalia **magnitude, incerteza, vieses e relevância clínica** com as regras específicas de cada desenho;
- entrega uma **interface interativa em 4 etapas** (estrutura do estudo → resultados observados → efeito e incerteza → interpretação clínica), com painel de fontes e gráficos (IC, forest plot, matriz 2 × 2, frequências naturais).

Uso: basta pedir naturalmente, anexando o artigo — "analisa criticamente esse artigo", "esse estudo muda a prática?", "prepara a leitura crítica desse trial para o journal club".

A skill apoia a leitura crítica da literatura e não substitui o julgamento clínico, diretrizes ou avaliações formais de risco de viés e certeza da evidência.

## revisao-sistematica-interativa

A partir de uma revisão sistemática ou metanálise em PDF (com o suplemento, se houver), a skill:

- conduz uma **leitura em módulos**: PORTAL (o documento e a decisão em jogo) → ALICERCE (o método da revisão) → SOLIDEZ (risco de viés, pesos, sensibilidade e certeza por desfecho) → BIFURCAÇÃO (a rota que você escolhe) → MAGNITUDE (efeito absoluto e relativo) → RAIZ (o estudo primário de maior peso) → NÚMEROS (o que o resultado diz e não diz);
- trabalha sob **ancoragem documental**: toda afirmação vem com o trecho literal e a página, o que o documento não diz é registrado como ausência (`∅`), e a IA não dá nota nem veredito — o julgamento é seu;
- **confere o documento com ele mesmo**: contagens de risco de viés contra a floresta, efeito absoluto contra o recálculo pelo risco basal, texto contra tabela;
- fecha com **PONTE** (explicação ao paciente em frequências naturais, benefício e dano lado a lado) e **CÁTEDRA** (síntese fiel para aula ou equipe, com o que ficou de fora);
- explica conceitos estatísticos a qualquer momento (**LÉXICO**: NNT, IC, OR, HR, I²…).

O motor `scripts/ancora.py` extrai o texto com página, localiza candidatos para cada item, **audita cada resposta** antes da entrega (trecho citado × página, número sem origem, linguagem especulativa ou de veredito), faz as contas de efeito absoluto e NNT passo a passo e gera o dossiê da sessão.

Instalar em todos os agentes, para todos os projetos:

```bash
npx skills add ffreua/skills --skill revisao-sistematica-interativa -g -a '*' -y
```

Ou peça ao seu agente: *"Instale a skill revisao-sistematica-interativa do repositório ffreua/skills usando npx skills, globalmente e para todos os agentes."* No Claude.ai, use o arquivo `.skill` da página de [Releases](../../releases).

Uso: anexe a revisão e peça naturalmente — "analise essa revisão", "dá para confiar nesse resultado?", "qual o GRADE?", "como explico isso ao paciente?", "vou apresentar na reunião".

Artigo primário isolado: `analise-de-artigos-cientificos`. A skill apoia a leitura crítica e não substitui o julgamento clínico nem avaliações formais (AMSTAR 2, RoB 2, GRADE).

## foslevodopa-calculo-relatorio

> ⚠️ **Sem dados que identifiquem o paciente.** O cálculo e o relatório usam só o esquema de medicamentos e dados clínicos. O nome do paciente sai em amarelo no relatório, para o médico completar no Word.

Conversa guiada, passo a passo, em três entregas — você escolhe até onde ir:

1. **LEDD** — cole a prescrição como você escreve ("Prolopa 250 1 cp 8/8h", "Stalevo 150 às 7h, 11h e 15h", "Sifrol ER 0,75 mg") e a skill reconhece cada fármaco, pede que você confira e calcula a **LEDD total pela Tabela 3 de Jost et al. (Mov Disord 2023)** — todos os antiparkinsonianos, com as regras especiais (inibidores da COMT só nas tomadas cobertas, safinamida 150 mg fixos, istradefilina, anticolinérgicos só com eficácia documentada, zonisamida fora).
2. **Infusão de VYALEV®** — separa a LEDD do **EL da bula** (Tabela 4: só a levodopa oral da vigília, × 1,33 com qualquer inibidor da COMT) e calcula a **taxa basal pela fórmula da bula, conferida na Tabela 5**, taxas baixa (noite) e alta, dose de ataque (Tabela 6), dose extra (Tabela 7), volume de 24 h, **frascos/dia e caixas/mês**, com os avisos (0,15 e 1,04 mL/h, 25 mL/dia, 5 doses extras). Conversão reduzida e opicapona × 1,5 só como escolha clínica declarada.
3. **Relatório para a operadora** — `.docx` no modelo do autor (justificativa técnico-assistencial, Rol da ANS, ADI 7265), já com os dados do médico, o esquema, o tempo OFF, as alternativas tentadas, o motivo para não DBS e a posologia calculada; o que a LGPD protege e o que faltar sai **em amarelo** para completar.

Além disso: **painel HTML interativo** que funciona sem internet (mexa na vigília, conversão e taxas e veja basal, posição na Tabela 5, frascos e avisos ao vivo), **texto de prescrição** no formato do guia, perfil do médico salvo só na máquina, e o motor `scripts/foslevodopa.py` (Python, sem dependências), com **autoteste** que reproduz os exemplos de Jost, o exemplo do modelo e as 28 faixas da Tabela 5, e confere que o painel calcula igual ao script.

```bash
npx skills add ffreua/skills --skill foslevodopa-calculo-relatorio -g -a '*' -y
```

Ou peça ao seu agente: *"Instale a skill foslevodopa-calculo-relatorio do repositório ffreua/skills usando npx skills, globalmente e para todos os agentes."*

Uso: "calcula a LEDD desse esquema", "converte para Vyalev", "quantos frascos por mês?", "faz o relatório para o plano". Apoio ao cálculo: a prescrição, o início em ambiente médico/hospitalar e a titulação são do médico (bula, item 8). Fontes: Jost et al., 2023; bula VYALEV® (Anvisa 1.9860.0023); Guia de Prescrição VYALEV®.

## hpo-neurogenetica

> ⚠️ **Use apenas casos sintéticos ou desidentificados.** Não informe nome ou iniciais, data de nascimento, prontuário, CPF, RG, cartão SUS, endereço, telefone, e-mail, nomes de familiares ou do serviço, fotos ou laudos com cabeçalho. Use idade e o quadro clínico. A skill exibe esse aviso em todo caso novo, verifica cada entrada e bloqueia exportações com identificadores.

A partir de um caso neurogenético desidentificado, a skill conduz uma trilha interativa — **TRIAGEM → FENÓTIPO → ENTREVISTA → DIFERENCIAL → GENES → PLANO → SÍNTESE** — e:

- **fenotipa com HPO verificado na fonte oficial**: cada código é conferido (ID, rótulo, vigência) e IDs obsoletos ou fundidos são detectados, inclusive quando a API devolve o substituto sem avisar;
- separa **estados clínicos** (presente, ausência avaliada, incerto, não avaliado) do **estado do código** (verificado, pendente, obsoleto);
- conduz **entrevista adaptativa**, uma pergunta por vez, escolhida pelo que mais muda a prioridade ou o próximo exame;
- roda **motores de similaridade fenotípica de verdade** (Monarch e PubCaseFinder), só com **consentimento explícito** e enviando apenas códigos HPO — e avisa quando um "casamento" é, na verdade, um achado oposto (ex.: arreflexia × hiper-reflexia);
- mostra a **validade gene–doença** por curador (GenCC, que inclui ClinGen), os painéis do PanelApp (Reino Unido e Austrália) e as **expansões de repetição** com limiares, apontando divergências e o que isso muda no exame a pedir;
- **confere variantes**: valida a descrição HGVS, aponta o equivalente MANE Select, mostra a frequência no gnomAD e a classificação atual do ClinVar para o mesmo alelo, com estrelas e data (com consentimento);
- **reanalisa laudos**: diz o que o método usado detecta e o que não detecta, extrai variantes, classe e zigosidade e aponta **o que foi reclassificado no ClinVar desde a data do exame**;
- **calcula a próxima pergunta** a partir das frequências anotadas no HPO, dizendo a força de cada sugestão (documentada, parcial, fraca);
- separa **cinco níveis de evidência** (fenótipo, validade, mecanismo, variante, confirmação) e pondera exames negativos pelo que eles detectam;
- traz **módulos por síndrome** (ataxias, paraparesias, epilepsias, distúrbios do movimento, neuromusculares, leucoencefalopatias e metabólicas) com os eixos que mais discriminam, os mimetizadores adquiridos, **o que o exame comum não detecta** e um roteiro obrigatório de **causas tratáveis** em todo caso;
- gera um **painel interativo do caso** (HTML, sem internet e sem identificadores) com simulação "e se": desmarque um achado e veja quais hipóteses perdem sustentação;
- exporta tabelas HPO e **Phenopacket v2** (rascunho com checagem estrutural).

O motor `scripts/neurogen.py` (Python, sem dependências) faz a checagem de privacidade, a verificação e busca de HPO, o ranqueamento, a consulta de genes e variantes, a leitura de laudos, a pergunta calculada, a validação e o painel do caso, e registra a **proveniência** de cada consulta. Onde não há internet, ele declara a fonte indisponível em vez de simular.

```bash
npx skills add ffreua/skills --skill hpo-neurogenetica -g -a '*' -y
```

Ou peça ao seu agente: *"Instale a skill hpo-neurogenetica do repositório ffreua/skills usando npx skills, globalmente e para todos os agentes."*

Uso: "vamos investigar um caso de ataxia", "codifique esses achados em HPO", "RFC1 é causa estabelecida de quê?", "essa variante foi reclassificada?", "reanalise este exoma" (sem cabeçalho). A skill apoia o raciocínio médico e não emite diagnóstico nem laudo.

## Estrutura do repositório

```
skills/
├── foslevodopa-calculo-relatorio/
│   ├── SKILL.md
│   ├── references/        (cálculo, relatório, caso, privacidade)
│   ├── assets/            (modelo do relatório .docx, painel.html)
│   └── scripts/foslevodopa.py
├── hpo-neurogenetica/
│   ├── SKILL.md
│   ├── references/        (etapas, fontes, neuro/ por síndrome)
│   └── scripts/neurogen.py
├── revisao-sistematica-interativa/
└── analise-de-artigos-cientificos/
    ├── SKILL.md
    ├── references/
    ├── assets/
    └── scripts/
```

Para adicionar uma skill nova, crie uma pasta em `skills/<nome-da-skill>/` com um `SKILL.md`. Os pacotes prontos para download ficam em `dist/`.

## Licença

MIT © Fernando Freua
