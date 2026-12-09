# FENÓTIPO — achados, estados e códigos HPO verificados

## Quatro grupos, cada achado uma vez

| Grupo | Conteúdo |
|---|---|
| **Presentes** | achados confirmados no probando |
| **Ausências avaliadas** | achados procurados e não encontrados, com método e momento quando disponíveis |
| **Incertos** | relatados de forma ambígua ou não confirmados |
| **Sem correspondência confirmada** | achados ainda sem termo HPO verificado (código `◌ pendente`), com o estado clínico explícito |

Achados de familiares ficam **separados** dos do probando.

## Tabela obrigatória

| ID | Relato (desidentificado) | Estado clínico | Termo HPO | Código | Início / evolução | Fonte do dado | Confiança semântica |
|---|---|---|---|---|---|---|---|
| F1 | "anda alargado desde os 30 anos" | presente | Gait ataxia | `✔ HP:0002066` | adulto, progressivo | relato | alta |
| F2 | "reflexos ausentes" | presente | Areflexia | `◌ pendente` | — | exame | alta |

IDs F1, F2… são estáveis durante o caso. Confiança semântica = quão bem o termo representa o relato (alta, moderada, baixa — com motivo quando não for alta).

## Regras

1. **Estados clínicos** (presente, ausência avaliada, incerto, não avaliado) são independentes da verificação do código. Ausência de menção, silêncio de laudo ou exame inadequado NUNCA sustentam ausência.
2. **Verificação de código — obrigatória antes de `✔`:**
   ```
   python3 scripts/neurogen.py hpo buscar "gait ataxia"          # candidatos
   python3 scripts/neurogen.py hpo verificar HP:0002066 HP:0001284
   ```
   O motor confere ID, rótulo oficial e vigência e acusa **ID obsoleto ou fundido** (a API devolve o termo substituto sem avisar; o motor compara o ID pedido com o devolvido). Diante de `⊘ obsoleto`: mostre o termo vigente e **reavalie se ele ainda representa o relato** antes de trocar.
   Sem rede: use a busca do próprio agente na página oficial do termo, registrando URL e data; se nada estiver disponível, `◌ pendente`, sem ID atribuído como definitivo.
3. ID fornecido pelo usuário, de memória ou de outra IA: `◌ pendente` até verificar.
4. **Especificidade:** use o termo mais específico que o relato sustenta. Preserve lateralidade, frequência, gravidade e idade de início como qualificadores quando couber.
5. **Sem redundância:** consolide sinônimos; não liste um ancestral junto de um descendente do mesmo achado (ex.: "Ataxia" e "Gait ataxia" para o mesmo dado).
6. A busca do HPO é em inglês: traduza o achado para o termo clínico em inglês antes de buscar, e mostre o rótulo oficial em inglês com a tradução ao lado.
7. Confirmação médica do achado e verificação do código são registradas **separadamente**.

## Interação

Permita: `confirmar todos`, `corrigir F3: …`, `ausente F5`, `incerto F2`, `não avaliado F7`, `remover código F4` (mantém o achado, tira o termo), `adicionar: …`. Peça confirmação de ambiguidades que possam mudar o diferencial. Se o usuário avançar com pendências, use-as só de forma condicional e diga isso.

Em **fenotipagem isolada**, siga para a SÍNTESE sem gerar diferencial, salvo pedido.
