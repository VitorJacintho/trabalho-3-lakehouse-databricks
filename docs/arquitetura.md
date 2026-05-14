# Arquitetura

A solução utiliza a arquitetura medalhão, separando o pipeline em camadas de acordo com o nível de tratamento dos dados.

```text
CSV no Volume
     ↓
Landing/Dados
     ↓
Bronze — Delta bruto
     ↓
Silver — Delta tratado
     ↓
Gold — Dimensões e fato
```

## Landing/Dados

Camada onde os arquivos CSV são armazenados no volume:

```text
/Volumes/workspace/landing/dados/
```

## Bronze

Camada de armazenamento bruto em Delta Lake. Os dados são lidos dos CSVs e salvos como tabelas gerenciadas.

## Silver

Camada de tratamento, com padronização de nomes de colunas, remoção de metadados da Bronze e adição de rastreabilidade.

## Gold

Camada analítica, com modelagem dimensional baseada em dimensões e tabela fato.

Tabelas principais:

- `gold.dim_cliente`
- `gold.dim_carro`
- `gold.dim_localidade`
- `gold.dim_tempo`
- `gold.fato_sinistro`
