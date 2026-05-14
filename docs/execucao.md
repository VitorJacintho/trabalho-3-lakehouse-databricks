# Execução

## 1. Preparar o ambiente

Executar o notebook:

```text
001_Preparando_ambiente
```

Ele cria os schemas e o volume da Landing.

## 2. Enviar os CSVs

Enviar os arquivos CSV para:

```text
/Volumes/workspace/landing/dados/
```

Arquivos esperados:

```text
apolice.csv
carro.csv
cliente.csv
endereco.csv
estado.csv
marca.csv
modelo.csv
municipio.csv
regiao.csv
sinistro.csv
telefone.csv
```

## 3. Rodar a Job principal

A Job deve executar os notebooks nesta sequência:

```text
001_Preparando_ambiente → 002_Bronze → 003_Silver → 004_Gold
```

## 4. Validar as tabelas

Executar:

```sql
SHOW TABLES IN bronze;
SHOW TABLES IN silver;
SHOW TABLES IN gold;
SELECT * FROM gold.fato_sinistro;
```
