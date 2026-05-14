# Databricks notebook source
# MAGIC %md
# MAGIC # 001 — Preparando ambiente
# MAGIC
# MAGIC Criação dos schemas e do volume utilizados no pipeline medalhão.

# COMMAND ----------

# MAGIC %sql
# MAGIC USE CATALOG workspace;
# MAGIC
# MAGIC CREATE SCHEMA IF NOT EXISTS landing
# MAGIC COMMENT 'Schema para armazenamento dos dados brutos na Landing';
# MAGIC
# MAGIC CREATE VOLUME IF NOT EXISTS landing.dados
# MAGIC COMMENT 'Volume para arquivos CSV da camada Landing/Dados';
# MAGIC
# MAGIC CREATE SCHEMA IF NOT EXISTS bronze
# MAGIC COMMENT 'Schema para dados brutos convertidos para Delta Lake';
# MAGIC
# MAGIC CREATE SCHEMA IF NOT EXISTS silver
# MAGIC COMMENT 'Schema para dados tratados e confiáveis';
# MAGIC
# MAGIC CREATE SCHEMA IF NOT EXISTS gold
# MAGIC COMMENT 'Schema para modelagem dimensional e tabelas analíticas';

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW SCHEMAS IN workspace;

# COMMAND ----------

display(dbutils.fs.ls('/Volumes/workspace/landing/dados/'))
