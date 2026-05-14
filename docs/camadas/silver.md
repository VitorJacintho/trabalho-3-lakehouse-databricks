# Camada Silver

A camada Silver lê as tabelas Delta da Bronze e aplica regras de qualidade.

## Principais tratamentos

- Padronização dos nomes das colunas para maiúsculo.
- Substituição de prefixos, por exemplo:
  - `CD_` para `CODIGO_`
  - `NM_` para `NOME_`
  - `DT_` para `DATA_`
  - `DS_` para `DESCRICAO_`
- Remoção de metadados da Bronze.
- Adição de metadados da Silver.

## Saída

Tabelas Delta no schema:

```text
workspace.silver
```
