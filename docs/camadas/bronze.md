# Camada Bronze

A camada Bronze lê os arquivos CSV da Landing e grava os dados em formato Delta Lake.

## Entrada

```text
/Volumes/workspace/landing/dados/*.csv
```

## Saída

Tabelas Delta no schema:

```text
workspace.bronze
```

## Metadados adicionados

- `data_hora_bronze`
- `nome_arquivo`
