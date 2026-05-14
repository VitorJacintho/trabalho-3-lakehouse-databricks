# Job no Databricks

A execução final do trabalho deve ser feita por uma Job encadeada.

## Ordem das tasks

```text
001_Preparando_ambiente
        ↓
002_Bronze
        ↓
003_Silver
        ↓
004_Gold
```

## Como executar

1. Acessar **Workflows** ou **Jobs & Pipelines**.
2. Abrir a Job criada para o trabalho.
3. Clicar em **Run now**.
4. Aguardar todas as tasks finalizarem com sucesso.
5. Conferir as tabelas criadas nas camadas Bronze, Silver e Gold.

## Notebook 005

O notebook `005_Destruindo` não faz parte da Job principal.

Ele deve ser usado somente para limpar o ambiente e reiniciar os testes do zero.
