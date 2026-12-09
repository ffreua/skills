# Privacidade — regras e procedimento

Doença rara + combinação rara de achados + idade + local já bastam para identificar uma pessoa. Por isso a privacidade não é uma etapa: é uma condição de todas.

## O que NUNCA pode entrar no caso

| Categoria | Exemplos | O que pedir no lugar |
|---|---|---|
| Nome, iniciais, apelido | "J.S.M.", "Sr. João", "paciente Maria" | "paciente", "probando", "P1" |
| Datas completas | nascimento, internação, exame com dia/mês/ano | idade ("aos 4 anos"), intervalo ("há 18 meses") |
| Documentos | CPF, RG, cartão SUS (CNS), passaporte | — |
| Registros institucionais | prontuário, matrícula, número de atendimento, número de amostra do laboratório | — |
| Contato e local | endereço, CEP, telefone, e-mail, cidade pequena | região ampla, se relevante ("Nordeste") |
| Terceiros | nomes de pais, irmãos, cônjuge; médico assistente; hospital | heredograma descrito por parentesco ("tio materno") |
| Imagens | fotos de rosto, de exames com cabeçalho, prints de prontuário | descrição do achado |
| Genótipo bruto | VCF, BAM, arquivos de sequenciamento | variantes relevantes em HGVS, sem identificador de amostra |

Idade, sexo, etnia ou ancestralidade (quando relevante para frequência alélica), consanguinidade e história familiar descrita por parentesco são permitidos.

## Procedimento obrigatório

1. **Aviso** no início de todo caso novo (texto em SKILL.md).
2. **Checagem** de cada entrada do usuário antes de processá-la. Com ambiente de execução:
   ```
   python3 scripts/neurogen.py privacidade -        # lê do stdin
   python3 scripts/neurogen.py privacidade --mascarar arquivo.txt
   ```
   O motor detecta CPF, CNS, RG, datas completas, e-mail, telefone, CEP, endereço, números de prontuário ou amostra, nomes após gatilhos ("paciente", "Sr.", "mãe", "Dr.") e iniciais. Ele nunca imprime o dado inteiro, só a categoria e um trecho mascarado. A checagem é heurística: complemente com sua leitura.
3. **Se houver identificador:**
   - marque `⛔ privacidade`;
   - NÃO repita, NÃO transcreva, NÃO resuma o dado;
   - diga, em uma frase, que categoria foi encontrada (ex.: "a mensagem contém uma data de nascimento e um número de prontuário") e peça a versão desidentificada;
   - siga apenas com o conteúdo clínico que não identifica.
4. **Nunca** grave identificadores em `caso.json`, no painel, na exportação ou no log de proveniência. `caso validar` repete a checagem antes de qualquer exportação.

## Envio a serviços externos

| Tipo de consulta | Dado enviado | Consentimento |
|---|---|---|
| Verificar ou buscar um termo HPO | um ID ou uma palavra | não exige (sem dado do caso) |
| Consultar um gene | um símbolo | não exige |
| Ranquear diferencial (Monarch, PubCaseFinder) | o **conjunto** de HPO presentes do caso | **exige**, explícito, uma vez por caso, registrado |
| Consultar variante do paciente (VariantValidator, ClinVar, gnomAD) | só a descrição HGVS | **exige**, explícito e separado do anterior |
| Anotações de uma doença (para a pergunta calculada) | um identificador OMIM/ORPHA | não exige |

Texto da pergunta de consentimento (adapte):

> Para ranquear o diferencial, posso enviar **apenas a lista de códigos HPO** deste caso (sem idade, sexo, texto ou genótipo) ao Monarch Initiative e ao PubCaseFinder, serviços públicos de pesquisa? A combinação de achados de uma doença rara pode, em tese, ajudar a reconhecer alguém; por isso pergunto.

Para variantes (adapte):

> Posso consultar **apenas a descrição da variante** (ex.: NM_…:c.…) no VariantValidator, no ClinVar e no gnomAD, sem nenhum outro dado do caso? Uma variante rara, em tese, pode ajudar a reconhecer uma família.

Se o usuário recusar, siga sem a consulta correspondente e diga isso. Os comandos `ranquear`, `variante` e `laudo` (na parte de reclassificação) recusam-se a enviar sem `--consentimento`; NUNCA passe essa opção sem o sim registrado.

**Laudos:** o comando `laudo` recusa-se a ler texto com identificador. Remova o cabeçalho (nome, prontuário, datas, médico, laboratório, número de amostra) ou use `privacidade --mascarar`. A data do exame entra só como ano ou ano-mês.

## Persistência

NÃO prometa que o caso ficará guardado. NÃO salve dados clínicos em repositórios, issues ou serviços de terceiros. Arquivos de sessão (`caso.json`, `proveniencia.jsonl`) ficam no ambiente local de trabalho e o usuário decide o que fazer com eles.
