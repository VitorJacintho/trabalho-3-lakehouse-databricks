-- Validações do Trabalho 3 — Lakehouse Databricks

-- Conferir schemas
SHOW SCHEMAS IN workspace;

-- Conferir tabelas por camada
SHOW TABLES IN bronze;
SHOW TABLES IN silver;
SHOW TABLES IN gold;

-- Conferir amostras Bronze
SELECT * FROM bronze.apolice LIMIT 10;
SELECT * FROM bronze.sinistro LIMIT 10;

-- Conferir amostras Silver
SELECT * FROM silver.apolice LIMIT 10;
SELECT * FROM silver.sinistro LIMIT 10;

-- Conferir dimensões Gold
SELECT * FROM gold.dim_cliente LIMIT 10;
SELECT * FROM gold.dim_carro LIMIT 10;
SELECT * FROM gold.dim_localidade LIMIT 10;
SELECT * FROM gold.dim_tempo LIMIT 10;

-- Conferir fato Gold
SELECT * FROM gold.fato_sinistro LIMIT 10;

-- Indicadores simples para apresentar
SELECT COUNT(*) AS total_clientes FROM gold.dim_cliente;
SELECT COUNT(*) AS total_carros FROM gold.dim_carro;
SELECT COUNT(*) AS total_localidades FROM gold.dim_localidade;
SELECT SUM(QTDE_SINISTRO) AS total_sinistros FROM gold.fato_sinistro;

-- Sinistros por localidade
SELECT l.NOME_MUNICIPIO,
       l.NOME_ESTADO,
       SUM(f.QTDE_SINISTRO) AS total_sinistros
  FROM gold.fato_sinistro f
       INNER JOIN gold.dim_localidade l
            ON f.FK_LOCALIDADE = l.SK_LOCALIDADE
 GROUP BY l.NOME_MUNICIPIO,
          l.NOME_ESTADO
 ORDER BY total_sinistros DESC;
