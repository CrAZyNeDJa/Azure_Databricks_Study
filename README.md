# 🏎️ Formula 1 Data Pipeline (Azure Databricks)

## 📌 Project Overview
This repository contains an end-to-end data engineering pipeline built on **Azure Databricks**. It processes historical and incremental Formula 1 data (races, drivers, constructors, circuits) using PySpark and Delta Lake, transforming raw files into business-ready analytical dashboards.

## 🏗️ Architecture
This project strictly follows the **Medallion Architecture** to guarantee data quality and reliability:

* **Landing Zone:** Raw JSON and CSV files ingested from the source.
* **Bronze Layer:** Raw data appended to Delta tables with metadata tracking (ingestion date).
* **Silver Layer:** Cleansed, deduplicated, and transformed data with enforced schemas.
* **Gold Layer:** Business-level aggregates ready for BI and reporting.
* **Control Table:** Custom batch-tracking mechanism to ensure idempotent, incremental data loads.
* **Governance:** Secured using Databricks Unity Catalog.

## 📂 Repository Structure

* **`/databricks-course-v1/`** * The core processing engine. Contains PySpark notebooks for environmental setup, schema creation, and the Medallion data transformations.
* **`/formula1-incremental-load-landing/`** * The mock landing zone containing the initial raw payload data (e.g., `circuits.csv`, `drivers.json`) organized by batch.
* **`/Lakeflow/`** * Contains the JSON blueprints for Databricks Workflows/Jobs. These configure the task dependencies, clusters, and orchestration schedules.
* **`/Dashboards/`** * Exported JSON configurations for Databricks analytical dashboards representing the final Gold layer outputs.

## 🛠️ Technologies Used
* **Compute:** Azure Databricks
* **Languages:** Python (PySpark), SQL
* **Storage Format:** Delta Lake, Parquet, JSON, CSV
* **Orchestration:** Databricks Workflows (Lakeflow)
* **Governance:** Unity Catalog
* **Version Control:** Git via Databricks Git Folders

## 🚀 Setup and Deployment Instructions

### 1. Clone the Repository
1. Open your Databricks Workspace.
2. Navigate to **Workspace** -> **Users** -> **Create Git Folder**.
3. Paste the URL of this GitHub repository.

### 2. Configure the Environment
1. Navigate to `/databricks-course-v1/00-common/01.environment-config.py`.
2. Ensure the Unity Catalog object names (catalog, schemas) and storage volume paths match your specific Databricks environment.
3. Run the setup notebook to initialize the `bronze`, `silver`, `gold`, and `control` schemas.

### 3. Deploy Orchestration
1. Open the Databricks **Workflows** UI.
2. Create a new Job.
3. Switch to the **JSON (Code)** view and paste the contents from the desired configuration file inside the `/Lakeflow/` directory.

### 4. Import Dashboards
1. Navigate to the Databricks **Dashboards** UI.
2. Click **Create** or **Import**.
3. Upload the corresponding JSON file from the `/Dashboards/` directory.