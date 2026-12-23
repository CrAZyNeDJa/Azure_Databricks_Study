# Pipeline Catalog

A notebook-by-notebook index in execution order. Paths are relative to the repository root.

## 01-fundamentals

Standalone course notebooks. No dependencies on the pipelines.

| Folder | Notebook | Topic |
|---|---|---|
| `introduction-to-notebooks` | `1.Notebooks Introduction` | Notebook basics |
| | `2.Magic Commands` | `%sql`, `%md`, `%run`, `%pip` |
| | `2.1 Environment Variables and Functions` | Config values and reusable functions |
| | `3.Databricks Utilities` | `dbutils` for widgets, secrets, and file system |
| | `4.Debugging Notebooks` | Debugging techniques |
| `introduction-to-delta-lake` | `01.Transaction Log` | How the Delta transaction log works |
| | `02.History and Time Travel` | `DESCRIBE HISTORY` and reading old versions |
| `introduction-to-unity-catalog` | `01.Introduction to Unity Catalog` | Catalogs, schemas, and permissions |
| | `02.Configure Access to Cloud Storage` | Storage credentials and external locations |

## 02-formula1-full-refresh

Full medallion pipeline that reprocesses all source files in one run. Catalog: `formula1`.

| Stage | Notebook | Output |
|---|---|---|
| `00-common` | `01.environment-config` | Catalog, schema, and volume names |
| | `02.bronze-helpers` | Ingestion helper functions |
| `01-setup` | `01.Setup Project Environment` | Creates `bronze`, `silver`, `gold` schemas |
| `02-bronze` | `01.Ingest Circuits File` through `06.Ingest Sprints File` | `bronze.circuits`, `races`, `constructors`, `drivers`, `results`, `sprints` |
| `03-silver` | `01.Transform Circuits Data` | `silver.circuits` |
| | `02.Transform Races Data` | `silver.races` |
| | `03.Transform Constructors Data` | `silver.constructors` |
| | `04.Transform Drivers Data` | `silver.drivers` |
| | `05.Transform Results Data` | `silver.results` (see variants below) |
| | `06.Transform Sprints Data` | `silver.sprints` |
| `04-gold` | `01.Build Races Dimension` | `gold.dim_races` |
| | `02.Build Constructors Dimension` | `gold.dim_constructors` |
| | `03.Build Drivers Dimension` | `gold.dim_drivers` |
| | `04.Build Results Fact` | `gold.fact_session_results` |
| | `91.Build Nationality Region Reference` | `gold.ref_nationality_region` (reference data) |
| `05-analytics` | `01.Build Driver Standings View` | `gold.v_driver_standing` |
| | `02.Build Constructor Standings View` | `gold.v_constructor_standing` |

## 03-formula1-incremental-load

Same medallion design as the full refresh, plus control tables, batch tracking, and MERGE-based upserts. Catalog: `formula1_incr`.

| Stage | Notebook | Output |
|---|---|---|
| `00-common` | `01.environment-config` | Names for catalog, schemas, and volume |
| | `02.bronze-helpers` | Ingestion helpers with `batch_id` support |
| | `03.silver-helpers` | MERGE helpers for Silver |
| | `04.gold-helpers` | Dimension and fact helpers for Gold |
| `01-setup` | `01.Setup Project Environment` | Creates schemas |
| | `02.Setup Batch Events` | Creates the `formula1.control.batch_events` table |
| `02-bronze` | `01.Ingest Circuits File` through `06.Ingest Sprints File` | Bronze tables, one batch at a time |
| `03-silver` | `01.Transform Circuits Data` through `06.Transform Sprints Data` | Silver tables, merged on business keys |
| | `05.Transform Results Data (Fully-Chained)` | Variant: single chained DataFrame pipeline |
| | `05.Transform Results Data (Step-by-Step)` | Variant: one named step per DataFrame |
| `04-gold` | `01.Build Races Dimension` through `04.Build Results Fact` | Gold dimensions and fact |
| | `91.Build Nationality Region Reference` | Reference data |
| `05-analytics` | `01.Build Driver Standings View`, `02.Build Constructor Standings View` | Standings views |
| `06-orchestration` | `00.Create Control Tables` | Creates `control.batch_control` |
| | `01.Identify Next Batch` | Sets `has_batch` (task value) for the next open batch |
| | `02.Create New Batch` | Registers the batch in `batch_control` |
| | `03.Complete Batch` | Marks the batch as processed after all layers succeed |

Run order for a batch is driven by [`orchestration/lakeflow-jobs`](../orchestration/README.md). You can also run the stage notebooks manually, passing the `p_batch_id` widget.

## Notes on the Silver results variants

`05.Transform Results Data` exists in three forms in each pipeline. They produce the same output:

- **Default:** the production version, using MERGE and the same helpers as the other Silver notebooks.
- **Fully-Chained:** the same logic in one long method chain. Useful for comparing styles.
- **Step-by-Step:** the same logic split into numbered steps. Useful for learning.

Schedule only the default in the full-refresh pipeline.
