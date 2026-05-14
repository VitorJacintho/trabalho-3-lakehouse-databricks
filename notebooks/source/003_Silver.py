# Databricks notebook source
# MAGIC %md
# MAGIC # 003 — Silver
# MAGIC
# MAGIC Leitura das tabelas Bronze, aplicação de regras de Data Quality e gravação na camada Silver.

# COMMAND ----------

spark.sql('USE CATALOG workspace')

from pyspark.sql import functions as F

# COMMAND ----------

def aplicar_regras_nome_coluna(coluna: str) -> str:
    """Padroniza nomes de colunas para a camada Silver."""
    nome = coluna.upper()
    nome = nome.replace('CD_', 'CODIGO_')
    nome = nome.replace('VL_', 'VALOR_')
    nome = nome.replace('DT_', 'DATA_')
    nome = nome.replace('NM_', 'NOME_')
    nome = nome.replace('DS_', 'DESCRICAO_')
    nome = nome.replace('NR_', 'NUMERO_')
    nome = nome.replace('_UF', '_UNIDADE_FEDERATIVA')
    return nome


def remover_colunas_se_existirem(df, colunas):
    existentes = [coluna for coluna in colunas if coluna in df.columns]
    if existentes:
        return df.drop(*existentes)
    return df


def gravar_silver(tabela: str):
    origem = f'bronze.{tabela}'
    destino = f'silver.{tabela}'

    df = spark.read.format('delta').table(origem)

    novas_colunas = [aplicar_regras_nome_coluna(coluna) for coluna in df.columns]
    df = df.toDF(*novas_colunas)

    df = remover_colunas_se_existirem(df, ['DATA_HORA_BRONZE', 'NOME_ARQUIVO'])

    df = (
        df.withColumn('NOME_TABELA_ORIGEM', F.lit(origem))
          .withColumn('DATA_HORA_SILVER', F.current_timestamp())
    )

    (
        df.write
          .format('delta')
          .mode('overwrite')
          .option('overwriteSchema', 'true')
          .saveAsTable(destino)
    )

    print(f'Tabela {destino} gravada com sucesso.')

# COMMAND ----------

tabelas = [
    'apolice',
    'carro',
    'cliente',
    'endereco',
    'estado',
    'marca',
    'modelo',
    'municipio',
    'regiao',
    'sinistro',
    'telefone'
]

for tabela in tabelas:
    gravar_silver(tabela)

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW TABLES IN silver;

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE DETAIL silver.apolice;
