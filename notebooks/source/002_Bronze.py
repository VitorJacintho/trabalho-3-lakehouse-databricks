# Databricks notebook source
# MAGIC %md
# MAGIC # 002 — Bronze
# MAGIC
# MAGIC Leitura dos CSVs da camada Landing/Dados e gravação em tabelas Delta Lake na camada Bronze.

# COMMAND ----------

spark.sql('USE CATALOG workspace')

caminho_landing = '/Volumes/workspace/landing/dados'

# Lista de arquivos/tabelas do trabalho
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

# COMMAND ----------

# Conferência dos arquivos enviados para o volume
display(dbutils.fs.ls(caminho_landing))

# COMMAND ----------

from pyspark.sql.functions import current_timestamp, lit

for tabela in tabelas:
    caminho_arquivo = f'{caminho_landing}/{tabela}.csv'

    df = (
        spark.read
             .option('header', 'true')
             .option('inferSchema', 'true')
             .csv(caminho_arquivo)
    )

    df = (
        df.withColumn('data_hora_bronze', current_timestamp())
          .withColumn('nome_arquivo', lit(f'{tabela}.csv'))
    )

    (
        df.write
          .format('delta')
          .mode('overwrite')
          .option('overwriteSchema', 'true')
          .saveAsTable(f'bronze.{tabela}')
    )

    print(f'Tabela bronze.{tabela} gravada com sucesso.')

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW TABLES IN bronze;

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE DETAIL bronze.apolice;
