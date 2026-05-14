# Databricks notebook source
# MAGIC %md
# MAGIC # 005 — Destruindo ambiente
# MAGIC
# MAGIC Notebook auxiliar para limpar o ambiente. Não deve ser usado na Job principal da apresentação.

# COMMAND ----------

# MAGIC %sql
# MAGIC DROP SCHEMA IF EXISTS workspace.bronze CASCADE;
# MAGIC DROP SCHEMA IF EXISTS workspace.silver CASCADE;
# MAGIC DROP SCHEMA IF EXISTS workspace.gold CASCADE;
# MAGIC DROP SCHEMA IF EXISTS workspace.landing CASCADE;

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW SCHEMAS IN workspace;
