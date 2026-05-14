# Trabalho 3 — Lakehouse com Databricks Free Edition

Projeto prático de construção de um pipeline de dados no **Databricks Free Edition**, utilizando a **Arquitetura Medalhão**:

```text
Landing/Dados → Bronze → Silver → Gold
```

O objetivo é carregar arquivos CSV para a camada Landing, transformar os dados em Delta Lake na camada Bronze, aplicar regras de qualidade na Silver e montar uma modelagem dimensional na Gold.

---

## Tecnologias utilizadas

- Databricks Free Edition
- Delta Lake
- PySpark
- SQL
- Jobs & Pipelines / Workflows
- GitHub
- MkDocs

---

## Estrutura do repositório

```text
trabalho-3-lakehouse-databricks/
│
├── notebooks/
│   ├── dbc/                 # Notebooks originais em formato .dbc
│   └── source/              # Notebooks em formato .py versionável
│
├── dados/                   # Local para armazenar os CSVs, se necessário
│
├── docs/                    # Documentação MkDocs
│   ├── index.md
│   ├── arquitetura.md
│   ├── execucao.md
│   ├── job.md
│   └── camadas/
│       ├── landing.md
│       ├── bronze.md
│       ├── silver.md
│       └── gold.md
│
├── evidencias/              # Prints da execução, tabelas e Job
├── validacoes/              # Consultas SQL de conferência
├── mkdocs.yml
└── README.md
```

---

## Arquivos CSV utilizados

Os arquivos esperados no volume do Databricks são:

```text
apolice.csv
carro.csv
cliente.csv
endereco.csv
estado.csv
marca.csv
modelo.csv
municipio.csv
regiao.csv
sinistro.csv
telefone.csv
```

No Databricks, eles devem ser enviados para o caminho:

```text
/Volumes/workspace/landing/dados/
```

---

## Ordem de execução dos notebooks

A Job principal deve executar os notebooks nesta ordem:

```text
001_Preparando_ambiente
        ↓
002_Bronze
        ↓
003_Silver
        ↓
004_Gold
```

O notebook `005_Destruindo` é apenas auxiliar para limpeza do ambiente e **não deve ficar dentro da Job principal**.

---

## O que cada notebook faz

### 001 — Preparando ambiente

Cria os schemas e o volume necessários:

- `workspace.landing`
- `workspace.landing.dados`
- `workspace.bronze`
- `workspace.silver`
- `workspace.gold`

### 002 — Bronze

Lê os arquivos CSV da Landing e grava cada tabela em formato Delta Lake na camada Bronze.

### 003 — Silver

Lê as tabelas da Bronze, aplica regras de Data Quality e grava os dados tratados na Silver.

### 004 — Gold

Lê os dados da Silver e cria a modelagem dimensional:

- `gold.dim_cliente`
- `gold.dim_carro`
- `gold.dim_localidade`
- `gold.dim_tempo`
- `gold.fato_sinistro`

### 005 — Destruindo

Remove os schemas criados no ambiente. Deve ser usado apenas quando for necessário reiniciar o trabalho do zero.

---

## Consultas de validação

Após executar a Job, validar com:

```sql
SHOW TABLES IN bronze;
SHOW TABLES IN silver;
SHOW TABLES IN gold;

SELECT * FROM gold.dim_cliente;
SELECT * FROM gold.dim_carro;
SELECT * FROM gold.dim_localidade;
SELECT * FROM gold.dim_tempo;
SELECT * FROM gold.fato_sinistro;
```

---

## Checklist para apresentação

- [ ] CSVs enviados para `/Volumes/workspace/landing/dados/`
- [ ] Job criada com os quatro notebooks principais
- [ ] Job executando com sucesso
- [ ] Tabelas criadas na Bronze
- [ ] Tabelas criadas na Silver
- [ ] Tabelas dimensionais criadas na Gold
- [ ] Tabela fato criada na Gold
- [ ] Prints adicionados na pasta `evidencias/`
- [ ] README atualizado
- [ ] MkDocs funcionando

---

## Como rodar a documentação localmente

Instalar o MkDocs:

```bash
pip install mkdocs
```

Rodar a documentação:

```bash
mkdocs serve
```

Gerar o site estático:

```bash
mkdocs build
```
