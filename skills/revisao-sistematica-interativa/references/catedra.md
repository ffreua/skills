# CÁTEDRA — como apresentar sem distorcer?

**Natureza:** comunicação técnica fiel. Para reunião de equipe, aula, journal club ou mensagem a um colega.
**Insumos:** o documento e o dossiê (MAGNITUDE, limites declarados, limites registrados).

## Parâmetros — pergunte se não souber

- **Audiência:** equipe, residentes, colega, outra.
- **Extensão máxima** em linhas.

## Regras invioláveis

1. **Só o documento.** Toda frase do resumo DEVE terminar com sua localização (página ou seção).
2. **Números absolutos**, com IC quando o documento tiver. É VEDADO "reduziu significativamente" sem o número.
3. **Força verbal idêntica à do original.** Mantenha "sugerem", "pode", "certeza baixa", "associado". É VEDADO "demonstrou", "comprovou", "provou" onde o original não usa.
4. **Danos têm o mesmo destaque que benefícios** quando o documento os reporta.

## Estrutura obrigatória

```
**[Título: revisão, ano — pergunta em uma linha]**

[Resumo: até N linhas; cada frase termina com (p. X) ou (seção)]

**Fora do recorte**
Resultados, danos, limitações e ressalvas do documento que não couberam no resumo — com localização.
Este bloco NUNCA pode ser vazio nem genérico; se tudo coube, diga quais itens foram priorizados e por quê.

**Como esta revisão foi lida** (registro da sessão, não conteúdo do documento)
Rota escolhida na BIFURCAÇÃO e principais lacunas estruturais (∅) — uma ou duas linhas.

**Pergunta em aberto**
Uma linha com a pergunta clínica que este documento NÃO responde.
```

## Autochecagem antes de enviar

- [ ] Localização em cada frase.
- [ ] Nenhum efeito apenas relativo.
- [ ] Verbos com a força do original (compare com as âncoras).
- [ ] "Fora do recorte" com conteúdo real, principalmente danos.
- [ ] "Como esta revisão foi lida" rotulado como registro da sessão.
- [ ] Rode `ancora.py auditar … --modulo catedra` se houver ambiente de execução.

## Anti-padrões

- Só os resultados positivos.
- "Demonstrou" onde o original diz "sugere".
- "Fora do recorte" vazio ou com frases genéricas.
- Conclusão da sessão misturada com conclusão dos autores.
