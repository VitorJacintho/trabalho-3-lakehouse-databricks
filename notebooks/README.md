# Notebooks

Esta pasta possui duas versões dos notebooks:

- `dbc/`: notebooks originais no formato `.dbc`, para importação direta no Databricks.
- `source/`: notebooks em formato `.py`, melhor para versionamento no GitHub.

## Ordem da Job

```text
001_Preparando_ambiente.py
002_Bronze.py
003_Silver.py
004_Gold.py
```

O notebook `005_Destruindo.py` deve ser executado manualmente apenas se for necessário apagar o ambiente e recomeçar.
