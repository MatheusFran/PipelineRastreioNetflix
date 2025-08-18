<<<<<<< HEAD
# 📊 Pipeline de Rastreamento Netflix

Este projeto implementa uma **Pipeline ETL** para rastrear informações de séries populares da Netflix, utilizando dados extraídos via **API** e **web scraping**. O pipeline trata, transforma e armazena os dados em um **Data Warehouse** modelado em **Star Schema**.

---

## 🚀 Tecnologias Utilizadas

* **Python** (Pandas, PySpark)
* **Airflow** (Orquestração)
* **PostgreSQL** (Data Warehouse)
* **Streamlit** (possível front-end para visualização)
* **Docker** (containerização)

---

## 🔄 Fluxo da Pipeline

1. **Ingestão**

   * Coleta de dados brutos da API e scraping
   * Armazenamento em camada de **staging**

2. **Transformação**

   * Tratamento de colunas com listas (gêneros, países de origem)
   * Explosão de listas em múltiplas linhas
   * Junção entre tabelas staging para criação de **tabela fato**

3. **Carga no Data Warehouse**

   * Estrutura de **Star Schema** com tabelas dimensão e fato

4. **Consulta & Visualização**

   * Queries SQL para análises
   * Possível integração com dashboards

---

## 📂 Estrutura do Projeto

```
PipelineRastreioNetflix/
│── dags/                 # DAGs do Airflow
│   ├── ingestion-data.py
│   ├── pipeline-transform.py
│
│── include/              # Scripts auxiliares
│   ├── staging/
│   ├── transform/
│   ├── transform-spark/
│
│── modelagem/            # Scripts de modelagem DW
│   ├── DW-starSchema.sql
│   ├── query.sql
│
│── tests/                # Testes automatizados
│── logs/                 # Logs do Airflow
```

---

## 📐 Diagrama da Pipeline

![Pipeline Netflix](/mnt/data/849a3d93-82d4-495f-bfb8-827ef454ab70.png)

---

## 📊 Modelagem Dimensional (Star Schema)

* **Fato**: Séries em Top

  * rank, weekly\_in\_top, popularidade, avaliações

* **Dimensões**:

  * `dim_genres`
  * `dim_countries`
  * `dim_series`

---

## ▶️ Como Executar

1. Clonar o repositório

```bash
git clone https://github.com/seu-repo/PipelineRastreioNetflix.git
```

2. Subir containers Docker

```bash
docker-compose up -d
```

3. Acessar o Airflow e acionar a DAG

```bash
http://localhost:8080
```

4. Executar consultas no Data Warehouse

```sql
SELECT * FROM fact_series;
```

---

## 📌 Próximos Passos

* Implementar dashboards no **Streamlit**
* Automatizar testes de qualidade de dados
* Integrar outras fontes de dados (ex: Twitter, Reddit)

---

👨‍💻 **Autor:** Matheus - Cientista de Dados & Programador
=======
# PipelineRastreioNetflix
>>>>>>> c70b41610c8285645fe7183f6f92afdc901166f4
