# O relatório para a operadora

Modelo: `assets/modelo-relatorio-vyalev.docx` (do autor da skill). O gerador abre o modelo e reescreve **só os trechos variáveis** — os que no modelo estão em vermelho com fundo amarelo. Texto fixo, fontes, estilos e as referências bibliográficas ficam como estão.

Na saída:
- **preto** = preenchido com o que o médico informou ou com o cálculo;
- **amarelo, vermelho, entre colchetes** = o médico completa no Word (no mínimo o nome do paciente). O comando lista essas pendências.

O texto do modelo está no masculino; com `paciente.sexo = "F"` a concordância muda em todo o documento ("A paciente…, portadora…").

## Seção a seção

| Onde | O que entra | De onde |
|---|---|---|
| Cabeçalho | Paciente **[amarelo]** · diagnóstico (fixo) · médico · especialidade · data de hoje | `medico`, `relatorio.data` |
| 1. Diagnóstico | ano do diagnóstico e anos de evolução; critérios (padrão do modelo) | `paciente.ano_diagnostico`, `clinico.criterios_diagnosticos` |
| 1. Quadro atual | parágrafo do modelo, ou o do médico | `clinico.quadro_atual` |
| 2. Tabela | tempo OFF/dia, tomadas de levodopa/dia, fonte dos dados; opcionais: discinesia h/dia, acinesia matinal, Hoehn e Yahr, MDS-UPDRS III | `clinico.*` |
| 2. Impacto e riscos | frase do modelo ou do médico; riscos do cardápio (abaixo) | `clinico.impacto_funcional`, `clinico.riscos` |
| 3. Mecanismo | **fixo** | — |
| 4.1 Esquema em uso | uma linha por medicamento: descrição, dose por tomada, tomadas/dia, dose diária | `medicamentos` |
| 4.1 EL | "Dose equivalente de levodopa (EL): N mg/dia, em T tomadas diárias" — **o EL da bula**, não a LEDD | cálculo |
| 4.2 Alternativas | fármaco, dose atingida, período, resultado/motivo. Sem lista, sai o esquema atual com "em uso" e o resultado em amarelo | `clinico.alternativas` |
| 5. Rol da ANS | DBS e cirurgia ablativa: motivo (cardápio) | `clinico.dbs`, `clinico.ablativa` |
| 6, 7 | **fixos** (registro Anvisa, natureza da terapia) | — |
| 8. Posologia | EL, basal (h de vigília), baixa (noturna, se houver horas), alta, extra, ataque, consumo (frascos/dia, frascos/mês, caixas/mês), local de início, duração; nota da fórmula com o volume previsto | cálculo + `clinico.local_inicio` |
| 9, 10 | **fixos** (evidências e benefício, com as referências do modelo) | — |
| 11. ADI 7265 | CRM/UF e RQE do médico; **data em que o médico conferiu o site da ANS** | `medico`, `relatorio.data_consulta_ans` |
| 12 | **fixo** (consentimento) | — |
| 13. Conclusão | nome do paciente **[amarelo]**; cidade e data; nome, título, CRM, RQE, clínica e endereço | `medico` |

**Não invente nada nas seções fixas.** Se o médico quiser mudar uma delas, ele edita no Word.

**Data da consulta à ANS (item 11):** só o médico pode afirmar que conferiu. Pergunte; sem resposta, fica `[dd/mm/aaaa]` em amarelo.

## Cardápios (o médico escolhe; aceite texto livre)

**Fonte dos dados (item 2):**
- avaliação clínica em consultório *(modelo)*
- diário motor de 3 dias (Hauser) e avaliação clínica em consultório
- relato do paciente e do cuidador e avaliação clínica em consultório

**Riscos (item 2), quantos quiser:**
- Risco de queda e de fratura, agravado pelos períodos OFF e pelo OFF imprevisível. *(modelo)*
- Perda de autonomia nas atividades de vida diária durante os períodos OFF, com dependência de cuidador.
- Disfagia e risco de aspiração nos períodos OFF.
- Discinesias incômodas, com risco de lesões e de exaustão.
- Acinesia matinal e noturna, com prejuízo do sono e dos cuidados pessoais.

**Estimulação cerebral profunda (item 5):**
- recusada pelo paciente, que não deseja submeter-se a procedimento invasivo *(modelo)*
- contraindicada por comprometimento cognitivo
- contraindicada por transtorno psiquiátrico não controlado
- contraindicada por comorbidades clínicas que elevam o risco cirúrgico
- contraindicada por alterações estruturais à ressonância magnética do encéfalo
- outro motivo (texto do médico)

**Cirurgia ablativa estereotáxica (item 5):**
- não indicada — os sintomas são bilaterais, e a lesão estereotáxica unilateral não contempla o quadro *(modelo)*
- mesmos motivos da DBS, se se aplicarem

**Alternativas já usadas (item 4.2)** — para cada fármaco: dose atingida, período ("desde 2020", "2019–2022", "em uso") e resultado (ex.: "sem controle das flutuações", "suspenso por alucinações", "náusea e hipotensão", "benefício insuficiente para a discinesia"). Use as palavras do médico.

## Depois de gerar
Entregue o `.docx` e a lista de pendências. Lembre: completar os campos amarelos, retirar o destaque, ler o documento inteiro, assinar. O relatório é do médico; a skill só monta.
