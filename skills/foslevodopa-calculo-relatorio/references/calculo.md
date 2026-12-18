# As contas e de onde vêm

A infusão segue **só a orientação do fabricante** (bula e Guia de Prescrição do VYALEV®). Tudo está em `scripts/tabelas.py` (números, com a fonte ao lado) e `scripts/motor.py` (regras). O painel HTML recebe os mesmos números por injeção, e o autoteste compara painel e script em dezenas de casos.

## Fontes
- **JOST** — Jost ST, et al. *Levodopa dose equivalency in Parkinson's disease: updated systematic review and proposals.* Mov Disord. 2023;38(7):1236-52. doi:10.1002/mds.29410. Tabela 3 (protocolo de conversão) e notas a–d da Tabela 1.
- **BULA** — VYALEV® (foslevodopa/foscarbidopa hidratada), bula para o profissional de saúde, AbbVie; Anvisa, registro nº 1.9860.0023. Item 8 (posologia), Tabelas 4 a 7; item 4 (contraindicações).
- **GUIA** — Guia Prático / Guia de Prescrição VYALEV®, AbbVie (BR-VYAL-260103): Tabela 1 (frascos por faixa), p. 9 (prescrição considera taxa alta e doses extras), p. 19–20 (ajustes de 0,03–0,05 mL/h; taxa baixa 10–30 % e alta 5–10 %).

## 1. LEDD (Jost 2023)
`mg/dia do fármaco × fator`, somados. Regras especiais:

| Fármaco | Regra |
|---|---|
| Levodopa imediata / Stalevo® | ×1 |
| Levodopa controlada (HBS, CR) | ×0,75 |
| Dupla liberação (Madopar DR®) | ×0,85 |
| Liberação prolongada IPX066 (Rytary®) | ×0,5 |
| Inalatória | ×0,69 |
| Gel intestinal (infusão jejunal) | ×1,11 |
| Foslevodopa SC (já em uso) | ×0,75 sobre a foslevodopa/dia |
| **Entacapona** | 0,33 × LEDD da levodopa **das tomadas feitas com ela** |
| **Tolcapona** | 0,5 × LEDD da levodopa das tomadas cobertas |
| **Opicapona** | 0,5 × LEDD de **toda** a levodopa do dia (dose única cobre 24 h) |
| Selegilina oral / SL; rasagilina | ×10 / ×80; ×100 |
| **Safinamida** | **150 mg fixos** com 50 ou 100 mg/dia |
| Pramipexol (sal / base) | ×100 / ×142,86 |
| Ropinirol; rotigotina; piribedil | ×20; ×30; ×1 |
| Apomorfina SC / SL | ×10 / ×1,5 |
| Bromocriptina; cabergolina; lisurida; pergolida; DHEC | ×10; ×66,67; ×100; ×100; ×5 |
| Amantadina imediata; ADS-5102; OS320 | ×1; ×1,25; ×1 |
| **Istradefilina** | 0,2 × (LEDD da levodopa + LEDD da COMT) |
| **Anticolinérgico** | 100 mg por dose **só** se a dose melhora o UPDRS-III em ≥ 5 pontos |
| **Zonisamida** | não soma (Jost: não usar a conversão fora do Japão) |

Exemplos de Jost conferidos pelo autoteste: levodopa 150 mg 4×/dia + opicapona 50 mg = **900**; levodopa 100 mg 3× + istradefilina 20 mg = **360**; foslevodopa 1.296 mg/dia = **972**.

Dois inibidores da COMT diferentes ao mesmo tempo: recusado (não há fator).

## 2. EL da bula (Tabela 4)
1. Some **só a levodopa oral tomada na vigília** (normalmente 16 h): ×1 liberação imediata (inclui suspensão enteral e a levodopa do Stalevo®), ×0,75 liberação sustentada/controlada/prolongada.
2. **Não** entram: levodopa de resgate, dose noturna, qualquer outro antiparkinsoniano.
3. Se **qualquer** inibidor da COMT for usado nas 24 h, em qualquer dose: **soma × 1,33** (o fator vai na soma, depois de tudo somado).
4. O fator é o mesmo para entacapona, tolcapona e opicapona (guia, p. 11: "independentemente da dose do inibidor da COMT").

Dupla liberação: a Tabela 4 não cita; a skill usa 0,75 e avisa.

## 3. Infusão (bula, item 8; guia)
- `EL16 = EL ÷ horas de vigília × 16`.
- **Taxa basal (mL/h) = [(EL × 0,92 × 1,41) ÷ 240] ÷ horas de vigília**, arredondada a 0,01 (passo da bomba), infundida 24 h. Conferida contra a **faixa da Tabela 5** (28 faixas de EL16, 0,15 a 1,04 mL/h).
- Vigília diferente de 16 h (guia, p. 13): ajuste o EL para 16 h — EL ÷ horas acordado × 16 — antes de consultar a Tabela 5. A fórmula da taxa já faz isso ao dividir pelas horas de vigília.
- Premissas do guia: o EL de 16 h é aumentado em 50 % para cobrir 24 h; a foslevodopa subcutânea é 8 % mais biodisponível (0,92); razão de peso molecular 1,41:1; 240 mg de foslevodopa por mL.
- Taxa baixa = basal × (1 − 10 a 30 %); taxa alta = basal × (1 + 5 a 10 %) (guia).
- **Dose de ataque** (Tabela 6): o mais próximo da primeira dose da manhã; 0,1 mL ≈ 17 mg de levodopa; bomba dá 0,1 a 3,0 mL em passos de 0,1. Pontos da tabela: 0,6 mL ≈ 100 mg; 0,9–1,2 ≈ 150–200; 1,5–1,8 ≈ 250–300; 2,0 ≈ 350.
- **Dose extra** (Tabela 7): 0,10 / 0,15 / 0,20 / 0,25 / 0,30 mL ≈ 17 / 25,5 / 34 / 42,5 / 51 mg; no máximo 1 por hora.
- **Volume/dia** = basal × (24 − h baixa − h alta) + baixa × h baixa + alta × h alta + extra × extras previstas.
- **Frascos/dia** = teto(volume ÷ 10), mínimo 1 — frasco de 10 mL (2.400 mg de foslevodopa), seringa válida por 24 h e descarte do que sobrar. **Caixas/mês** = teto(frascos × 30 ÷ 7).
- Avisos: taxa < 0,15; **qualquer taxa > 1,04 mL/h** (não deve exceder; ≈ 4.260 mg de levodopa/dia); volume > 25 mL/dia (6.000 mg de foslevodopa, dose máxima); ≥ 5 doses extras/dia (rever a basal); ataque fora de 0,1–3,0 mL.

Exemplo do próprio modelo de relatório, reproduzido pelo autoteste: EL 875 mg, vigília 18 h → basal **0,26**, baixa −30 % **0,18**, alta +10 % **0,29** mL/h, ataque 0,6 mL ≈ 100 mg, extra 0,20 mL ≈ 34 mg, **1 frasco/dia**.

## 4. Contraindicações da bula (item 4) — para o médico conferir
Hipersensibilidade aos componentes; glaucoma de ângulo fechado; doença cardiovascular, cerebrovascular, endócrina, renal, hepática, hematológica ou pulmonar não compensada (inclui asma); IMAO não seletivo ou MAO-A (suspender ≥ 2 semanas antes; IMAO-B na dose recomendada pode seguir); lesão cutânea suspeita ou história de melanoma; amina simpaticomimética; feocromocitoma, hipertireoidismo, síndrome de Cushing.
