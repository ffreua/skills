# Privacidade (LGPD) na prática

**Princípio:** o cálculo e o relatório não precisam saber quem é o paciente. A identificação é posta pelo médico, no Word, no fim.

## O que nunca entra (nem no chat, nem no `caso.json`)
Nome ou iniciais, data de nascimento, CPF, RG, CNS/cartão SUS, carteirinha do plano, número de prontuário, endereço, telefone, e-mail, nome de familiares, fotos, receita ou laudo com cabeçalho.

## O que pode entrar
Sexo (só para a concordância do texto), ano do diagnóstico, dados clínicos (OFF, discinesia, escalas), o esquema de medicamentos e os dados **do próprio médico** (nome, CRM, RQE, clínica, endereço profissional).

## O que a skill faz
- Mostra o aviso no início de todo caso.
- `privacidade` (e também `calcular`, `painel` e `relatorio`) recusa o caso com campo de identificação (`nome`, `cpf`, `nascimento`, `carteirinha`…) ou com texto que tenha formato de CPF, cartão SUS, telefone, e-mail ou data completa — fora dos blocos `medico` e `relatorio`.
- O relatório sai com **[Nome do paciente]** em amarelo, em três lugares (cabeçalho, item 1 e item 13).
- O perfil do médico fica só na máquina dele (`~/.foslevodopa/medico.json`), e pode ser apagado com `medico --apagar`.
- Nada vai para a internet: o script e o painel funcionam sem rede.

## Se o médico mandar um identificador mesmo assim
Pare. Não repita o dado, não o grave. Peça a versão sem identificação e continue só com o que não identifica. Se veio dentro de um arquivo (receita fotografada, PDF), use só o esquema de medicamentos e diga que o restante foi ignorado.
