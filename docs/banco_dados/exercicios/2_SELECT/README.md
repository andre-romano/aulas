# Exercício - Comandos SELECT

1) Importe o banco de dados descrito no arquivo [./BANCO_DE_DADOS.sql](./BANCO_DE_DADOS.sql) no MySQL
2) Crie comandos SQL para responder às perguntas abaixo.

> [!TIP]
> Se lembre da ordem dos comandos SELECT.

- **SELECT** atributos
- **FROM** tabelas
- **WHERE** condicao_logica
- **GROUP BY** atributos
- **HAVING** condicao_logica
- **ORDER BY** atributos **\[DESC\]**

> [!TIP]
> Estude os slides dos comandos SELECT.

## Perguntas

1) Mostre todas as colunas da tabela clientes
2) Mostre somente as colunas nome, email, cidade de clientes
3) Ordene os clientes por nome em ordem alfabética
4) Ordene os clientes por idade em ordem decrescente
5) Ordene os clientes por cidade em ordem alfabética e, dentro de cada cidade, por saldo em ordem decrescente
6) Selecione os clientes que são de 'São Paulo'
7) Selecione os clientes com idade maior que 30
8) Selecione os clientes cujo nome começa com 'A'
9) Selecione os clientes cujo primeiro nome tem exatamente 5 caracteres
10) Selecione os clientes cuja idade é nula
11) Selecione os clientes cujo email é nulo
12) Selecione os clientes cujo email e idade são não nulos
13) Selecione as cidades que têm um saldo médio maior que 150
14) Selecione os clientes convertendo seus nomes para minusculas e emails para maiusculas
15) Selecione a idade máxima dos clientes
16) Selecione a soma dos saldos de todos os clientes
17) Selecione a média das idades dos clientes:
18) Selecione clientes cujo saldo é maior que a média de saldo de todos os clientes (estude o slide de SUBCONSULTAS SQL para resolver esta questão)
19) Selecione a média de idade por cidade e mostrar apenas cidades com média de idade maior que 30 (estude o slide de SUBCONSULTAS SQL para resolver esta questão)
20) Selecione todos os clientes e calcule um saldo atualizado com 10% de acréscimo
21) Selecione todos os clientes que têm saldo maior que 150 e idade menor que 30
22) Selecione todos os clientes que são de 'São Paulo' ou 'Rio de Janeiro'
23) Selecione todos os clientes que não são de 'Curitiba'
24) Selecione todos os clientes cujo saldo é maior que o saldo de pelo menos um cliente de 'São Paulo' (estude o slide de SUBCONSULTAS SQL para resolver esta questão)
25) Selecione todos os clientes cuja idade é menor que a idade de pelo menos um cliente de 'Rio de Janeiro' (estude o slide de SUBCONSULTAS SQL para resolver esta questão)
26) Selecione todos os clientes cujo saldo é maior que o saldo de todos os clientes de 'Curitiba' (estude o slide de SUBCONSULTAS SQL para resolver esta questão)
27) Selecione todos os clientes cuja idade é menor que a idade de todos os clientes de 'Belo Horizonte' (estude o slide de SUBCONSULTAS SQL para resolver esta questão)

## Solução

Confira suas respostas com a solução do exercício, descrita no arquivo [./SOLUCAO.sql](./SOLUCAO.sql)
