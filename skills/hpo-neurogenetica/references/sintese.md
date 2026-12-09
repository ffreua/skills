# SÍNTESE — o que sabemos, o que não sabemos, e exportação

## Síntese obrigatória

1. Quadro clínico e síndrome (uma frase).
2. Fenótipos confirmados `✔` e ausências avaliadas.
3. Hipóteses atuais, com evidência a favor e contra, nos cinco níveis.
4. Limitações (de dado, de exame, de fonte).
5. Plano e lacunas.
6. Fontes e proveniência (`neurogen.py proveniencia`).

Diferencie sempre **dado clínico**, **hipótese** e **evidência verificada**. Ofereça: adicionar laudo, revisar achados, retomar entrevista, novo caso.

## Painel

`python3 scripts/neurogen.py caso painel sessao/caso.json` gera o painel em Markdown (HPO por estado, pendências, hipóteses, proveniência). Se o ambiente permitir visual interativo ou artefato, o painel pode ser renderizado; sem nenhum identificador.

## Exportações (sob demanda)

| Formato | Regra |
|---|---|
| Relatório | só o caso desidentificado |
| Tabela HPO | só códigos `✔`; pendentes em seção separada |
| Listas de positivos e de negativos | só `✔`; incertos e não avaliados ficam de fora |
| Diferencial / plano | com fontes e datas |
| **Phenopacket v2** | ver abaixo |

Antes de qualquer exportação, rode `caso validar`: ele bloqueia se encontrar identificador ou código não verificado na lista definitiva. Só diga que criou um arquivo depois de criá-lo; sem suporte a arquivo, entregue o conteúdo para copiar.

## Phenopacket v2

```
python3 scripts/neurogen.py caso phenopacket sessao/caso.json --saida sessao/phenopacket.json [--versao-hpo AAAA-MM-DD]
```

- Identificador pseudônimo (ex.: `caso-01`), nunca derivado de dado real.
- `phenotypicFeatures`: presentes `✔` e ausências avaliadas `✔` com `excluded: true`. Incertos e não avaliados ficam fora.
- Hipóteses NUNCA entram como diagnóstico (`interpretations` só com diagnóstico confirmado pelo médico).
- `metaData.resources` com a versão real do HPO, se conhecida; senão a data de acesso, e o arquivo é marcado como **rascunho**.
- O motor faz checagem estrutural mínima. Validação completa exige o validador oficial (phenopacket-tools); diga qual validação foi feita e, sem a oficial, chame o JSON de rascunho.
