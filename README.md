# Skills — Fernando Freua

Coleção de skills para agentes de IA (Claude Code, Cursor, Codex, OpenCode e outros), com foco em medicina baseada em evidências, neurologia e comunicação científica em português brasileiro.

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

```bash
npx skills add ffreua/skills --skill revisao-sistematica-interativa -g -a '*' -y
```

Anexe a revisão (e o suplemento, se houver) e peça "analise essa revisão". A skill trabalha sob **ancoragem documental**: toda afirmação vem com o trecho literal e a página, o que o documento não diz é registrado como ausência (`∅`) e nenhuma nota ou veredito é dado no lugar do seu julgamento.

| Módulo | Pergunta |
|---|---|
| **PORTAL** | O que temos em mãos e qual decisão está em jogo? |
| **ALICERCE** | A revisão foi construída com método? (sete itens estruturais ◆ e três de contexto ◇) |
| **SOLIDEZ** | Os estudos que sustentam o desfecho resistem à inspeção? (risco de viés, pesos, teste de estresse, certeza) |
| **BIFURCAÇÃO** | Por qual rota seguir — 🟢 firme, 🟡 com ressalva, 🟠 descida, 🔴 interrompida? (você escolhe) |
| **MAGNITUDE** | Quanto muda, em números absolutos, e com que certeza? |
| **RAIZ** | O que o estudo de maior peso fez de fato? (matrizes para ECR, coorte, caso-controle, acurácia, conglomerados, não inferioridade) |
| **NÚMEROS** | O que este resultado diz e o que não autoriza dizer? |
| **LÉXICO** | O que significa este conceito? (a qualquer momento) |
| **PONTE** | Como dizer isso ao paciente, com benefício e dano lado a lado? |
| **CÁTEDRA** | Como apresentar à equipe sem distorcer? |

O motor `scripts/ancora.py` extrai o texto com página, localiza candidatos para cada item, **audita** cada resposta (trecho citado × página, número sem origem, linguagem especulativa ou de veredito), faz as contas de efeito absoluto e NNT passo a passo e gera o dossiê final da sessão.

Artigo primário isolado: `analise-de-artigos-cientificos`. Revisão sistemática, metanálise ou overview: esta skill.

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
