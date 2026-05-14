# Trabalho 3 — Lakehouse com Databricks

Este projeto implementa um pipeline de dados no Databricks Free Edition utilizando a arquitetura medalhão.

## Objetivo

Construir um fluxo de dados dividido em camadas:

```text
Landing/Dados → Bronze → Silver → Gold
```

## Resumo do fluxo

1. Os arquivos CSV são enviados para o volume da camada Landing.
2. A camada Bronze lê os arquivos CSV e grava em Delta Lake.
3. A camada Silver aplica padronização e regras de qualidade.
4. A camada Gold cria tabelas dimensionais e tabela fato.
5. Uma Job encadeia a execução dos notebooks.

## Notebooks principais

| Ordem | Notebook | Função |
|---:|---|---|
| 1 | `001_Preparando_ambiente` | Cria schemas e volume |
| 2 | `002_Bronze` | CSV para Delta na Bronze |
| 3 | `003_Silver` | Tratamento e Data Quality |
| 4 | `004_Gold` | Modelagem dimensional |

O notebook `005_Destruindo` é apenas auxiliar para limpeza do ambiente.
