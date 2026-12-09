# Módulos neurológicos — como usar

Guias por síndrome para orientar FENÓTIPO, ENTREVISTA, DIFERENCIAL e PLANO. Carregue **só o módulo da síndrome do caso** (definida na síntese sindrômica da TRIAGEM); em quadros mistos, no máximo dois.

| Síndrome predominante | Módulo |
|---|---|
| Ataxia (cerebelar, sensitiva, mista) | `ataxias.md` |
| Paraparesia espástica | `paraparesias.md` |
| Epilepsia, encefalopatia epiléptica, mioclonia progressiva | `epilepsias.md` |
| Distonia, coreia, parkinsonismo, discinesias paroxísticas | `movimento.md` |
| Fraqueza muscular, miotonia, neuropatia hereditária, AME | `neuromuscular.md` |
| Leucoencefalopatia, regressão, doença metabólica/mitocondrial | `leuco-metabolicas.md` |
| **Sempre, em todo caso** | `trataveis.md` |

## Regras de uso

1. Estes guias trazem **conhecimento clínico consolidado para orientar o raciocínio**, não fonte para citar. Toda associação gene–doença e herança usada no caso DEVE ser confirmada com `neurogen.py gene` (GenCC/ClinGen, PanelApp) e registrada com a fonte e a data.
2. As listas de genes são **exemplos de alta relevância**, não painéis completos. Para cobertura, use o painel do PanelApp correspondente (o comando `gene` mostra os painéis de cada gene).
3. A coluna **"o exame comum não detecta"** é obrigatória no PLANO: antes de aceitar um exame negativo, confira se o mecanismo da hipótese está nela.
4. `trataveis.md` é lido em **todo** caso: causas tratáveis plausíveis que ainda não foram excluídas DEVEM aparecer no diferencial e no plano, mesmo se pouco prováveis.
5. NUNCA apresente orientação terapêutica como prescrição: aponte que existe tratamento específico e que a conduta é do médico assistente.
