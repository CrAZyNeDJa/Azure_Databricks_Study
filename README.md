# 🏎️ Formula 1 Lakehouse on Azure Databricks

[![Azure Databricks](https://img.shields.io/badge/Azure%20Databricks-0078D4?logo=microsoftazure&logoColor=white)](https://learn.microsoft.com/azure/databricks/)
[![PySpark](https://img.shields.io/badge/PySpark-E25A1C?logo=apachespark&logoColor=white)](https://spark.apache.org/docs/latest/api/python/)
[![Delta Lake](https://img.shields.io/badge/Delta%20Lake-00ADD8?logo=delta&logoColor=white)](https://delta.io/)
[![Unity Catalog](https://img.shields.io/badge/Unity%20Catalog-512BD4)](https://learn.microsoft.com/azure/databricks/data-governance/unity-catalog/)

An end-to-end data engineering project that builds a **medallion lakehouse** from raw Formula 1 data (1950 to 2025), covering both a one-off **full refresh** load and a **batch-tracked incremental load** with idempotent, restartable processing. Results are served through SQL views and Databricks dashboards.

> Built as a hands-on study project on Azure Databricks, extended into a reference implementation of production-style patterns: control tables, batch orchestration, and Unity Catalog governance.

---

## ✨ What this project demonstrates

| Area | What is implemented |
|---|---|
| **Data modelling** | Medallion architecture (Bronze, Silver, Gold), star schema with dimensions (`dim_races`, `dim_drivers`, `dim_constructors`) and a `fact_session_results` fact table |
| **Incremental processing** | Control table (`batch_control`), batch identification, idempotent re-runs, per-batch filtering with `batch_id` |
| **Spark / PySpark** | DataFrame transformations, schema enforcement, deduplication, reusable helper modules loaded with `%run` |
| **Delta Lake** | Managed Delta tables, `saveAsTable`, time travel and transaction-log exercises |
| **Orchestration** | Databricks Lakeflow Jobs with a conditional task (run only when a batch is open) and a parent/child job design |
| **Governance** | Unity Catalog catalogs, schemas, and volumes for landing-zone storage |
| **BI** | SQL views for driver and constructor standings, plus exported Databricks dashboards |

---

## 🏗️ Architecture

```
 Landing Zone (JSON / CSV)                Bronze                 Silver                 Gold
 ─────────────────────────   ──────────────────────   ────────────────────   ────────────────────────────
  circuits.csv        ─┐                                                       dim_races
  races.csv           ─┤     bronze.circuits          silver.circuits          dim_constructors
  constructors.json   ─┼──►  bronze.races      ──►    silver.races      ──►    dim_drivers
  drivers.json        ─┤     bronze.constructors      silver.constructors      fact_session_results
  results/*.json      ─┤     bronze.drivers           silver.drivers           ref_nationality_region
  sprints/*.json      ─┘     bronze.results           silver.results                 │
                             bronze.sprints           silver.sprints                 ▼
                                    ▲                                        05-analytics views
                                    │                                   v_driver_standing
                              control.batch_control ◄── batch tracking ─┘   v_constructor_standing
```

The full data model lives in [`docs/images/`](docs/images/) as ERD diagrams. The design is explained step by step in [`docs/architecture.md`](docs/architecture.md).

---

## 📂 Repository structure

```
Azure_Databricks_Study/
├── notebooks/
│   ├── 01-fundamentals/                    # Databricks basics: notebooks, Delta Lake, Unity Catalog
│   ├── 02-formula1-full-refresh/           # Pipeline 1: reload everything in one run
│   └── 03-formula1-incremental-load/       # Pipeline 2: batch-tracked incremental pipeline
├── orchestration/
│   └── lakeflow-jobs/                      # Lakeflow job definitions (JSON + Python SDK)
├── dashboards/                             # Exported Databricks dashboards (Gold / analytics layer)
├── data/
│   └── landing-zone/                       # Simulated source drops, one folder per batch (2025-01 to 2025-24)
└── docs/
    ├── architecture.md                     # Design decisions and layer responsibilities
    ├── pipeline-catalog.md                 # Notebook-by-notebook index in execution order
    ├── setup-guide.md                      # Step-by-step deployment on Azure Databricks
    └── images/                             # ERD and architecture diagrams
```

| Folder | Purpose | Details |
|---|---|---|
| `notebooks/01-fundamentals` | Core Databricks skills: magic commands, widgets, `dbutils`, Delta time travel, Unity Catalog | [Pipeline catalog](docs/pipeline-catalog.md#01-fundamentals) |
| `notebooks/02-formula1-full-refresh` | Full medallion pipeline, all batches processed at once | [Pipeline catalog](docs/pipeline-catalog.md#02-formula1-full-refresh) |
| `notebooks/03-formula1-incremental-load` | Incremental pipeline driven by a control table and batch loop | [Pipeline catalog](docs/pipeline-catalog.md#03-formula1-incremental-load) |
| `orchestration/lakeflow-jobs` | Three Lakeflow jobs: batch orchestration, incremental refresh, full refresh | [Orchestration notes](orchestration/README.md) |
| `data/landing-zone` | Mock source system: 24 batch folders of Formula 1 files | [Landing zone notes](data/README.md) |

---

## 🛠️ Tech stack

- **Compute:** Azure Databricks
- **Languages:** Python (PySpark), SQL (Spark SQL / Databricks SQL)
- **Storage:** Delta Lake, Parquet, JSON, CSV, Unity Catalog Volumes
- **Orchestration:** Databricks Lakeflow Jobs, Databricks SDK for Python
- **Governance:** Unity Catalog (catalogs, schemas, volumes)
- **BI:** Databricks Dashboards, SQL views
- **Version control:** Git, Databricks Git Folders

---

## 🚀 Getting started

Follow the full guide in [`docs/setup-guide.md`](docs/setup-guide.md). In short:

1. **Clone** the repo into a Databricks Git Folder.
2. **Configure** the catalog, schemas, and volume names in each pipeline's `00-common/01.environment-config.py`.
3. **Run** the setup notebooks (`01-setup`) to create the schemas and control tables.
4. **Load** a landing-zone batch, then run the pipeline notebooks or the Lakeflow job.
5. **Import** the dashboards from `dashboards/` into the Databricks Dashboards UI.

---

## 🗺️ Roadmap

- [x] Full-refresh medallion pipeline
- [x] Incremental pipeline with control table and batch orchestration
- [x] Lakeflow job definitions and Unity Catalog governance
- [x] Restructured repository and documentation
- [ ] Data quality checks (expectations) on Silver tables
- [ ] CI validation of notebook links and job JSON
- [ ] Unit tests for helper modules using `pytest` and `chispa`

---

## 📚 Learning resources

Notebooks in `01-fundamentals` follow the Databricks course material. For further reading:

- [Azure Databricks documentation](https://learn.microsoft.com/azure/databricks/)
- [Delta Lake documentation](https://docs.delta.io/)
- [Unity Catalog documentation](https://learn.microsoft.com/azure/databricks/data-governance/unity-catalog/)

---

## 👤 Author

**CrAZyNeDJa** · [GitHub](https://github.com/CrAZyNeDJa)
