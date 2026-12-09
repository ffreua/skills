# Skills — Fernando Freua

Coleção de skills para agentes de IA (Claude Code, Claude.ai, Cursor, Codex, OpenCode e outros), com foco em medicina baseada em evidências, neurologia e comunicação científica em português brasileiro.

## Skills disponíveis

| Skill | O que faz |
|---|---|
| [`analise-de-artigos-cientificos`](skills/analise-de-artigos-cientificos) | Interpretação crítica e interativa de artigos científicos da saúde: identifica o delineamento, extrai resultados com rastreabilidade, avalia magnitude, incerteza, vieses e relevância clínica, e entrega uma interface interativa em 4 etapas. |
| [`revisao-sistematica-interativa`](skills/revisao-sistematica-interativa) | Leitura ancorada e interativa de revisões sistemáticas e metanálises: a IA localiza e transcreve com página, você julga. Percorre método, solidez da evidência, rota de decisão, efeitos absolutos e estudo primário de maior peso, e fecha com a conversa com o paciente e a síntese para a equipe. |
| [`hpo-neurogenetica`](skills/hpo-neurogenetica) | Investigação neurogenética em seis etapas, com fenotipagem HPO verificável, entrevista adaptativa e planejamento molecular para revisão médica. |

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

### Claude.ai (web e app)

O `npx skills` instala em agentes de linha de comando e IDEs. Para usar no Claude.ai, baixe o arquivo `.skill` da página de [Releases](../../releases) e envie em **Configurações → Capacidades → Skills**.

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

## hpo-neurogenetica

```bash
npx skills add ffreua/skills --skill hpo-neurogenetica
```

No agente, solicite uma investigação neurogenética e apresente um caso sintético ou desidentificado. A disponibilidade de controles visuais, fontes online e exportação depende do agente.

## Estrutura do repositório

```
skills/
├── hpo-neurogenetica/
├── revisao-sistematica-interativa/
└── analise-de-artigos-cientificos/
    ├── SKILL.md
    ├── references/
    ├── assets/
    └── scripts/
```

Para adicionar uma skill nova, crie uma pasta em `skills/<nome-da-skill>/` com um `SKILL.md`.

## Licença

MIT © Fernando Freua
