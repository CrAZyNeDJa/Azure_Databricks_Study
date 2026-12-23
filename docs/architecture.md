# Architecture

This document explains how data moves through the Formula 1 lakehouse, why each layer exists, and the design decisions behind the incremental load.

## 1. Medallion layers

| Layer | Schema | Responsibility | Write pattern |
|---|---|---|---|
| **Landing zone** | Unity Catalog volume `landing/files` | Raw files as delivered by the source (CSV / JSON), one folder per batch | Files only, never modified |
| **Bronze** | `bronze` | Raw data as-is plus lineage metadata: `ingestion_timestamp`, `source_file`, and `batch_id` (incremental pipeline) | Overwrite with `replaceWhere` on `batch_id`, so a re-run replaces only its own batch |
| **Silver** | `silver` | Cleansed, typed, deduplicated, renamed to snake_case, business keys validated | MERGE (upsert) on business keys (incremental pipeline) |
| **Gold** | `gold` | Star schema (dimensions and facts) and reference data ready for BI | MERGE (upsert) on business keys (incremental pipeline) |
| **Analytics** | `gold` views | `v_driver_standing` and `v_constructor_standing`, consumed by dashboards | Views, always current |

Each layer only reads from the layer before it. Bronze keeps the raw shape so the pipeline can always be replayed from the source.

## 2. Full refresh vs incremental load

The repository contains two implementations of the same pipeline.

| | `02-formula1-full-refresh` | `03-formula1-incremental-load` |
|---|---|---|
| Scope | Reprocesses all source files in one run | Processes one landing-zone batch per run |
| Batch tracking | None | `control.batch_control` table |
| Re-runs | Safe, but reprocesses everything | Safe, idempotent per batch |
| Orchestration | `job_formula1_lakehouse_full_refresh` | `job_formula1_incremental_batch_orchestration` |
| Typical use | Initial load, rebuilds, or recovery from scratch | Ongoing loads as new files arrive |

## 3. Incremental load design

The incremental pipeline uses a control table to know which batch is next and what has already been loaded.

```
 ┌──────────────────────┐   has_batch = true    ┌──────────────────────┐
 │ 01 Identify Next     │ ────────────────────► │ 02 Create New Batch  │
 │    Batch             │                        │  (insert into        │
 └──────────────────────┘                        │   batch_control)     │
          │ has_batch = false                    └──────────┬───────────┘
          ▼                                                 ▼
       (stop)                                  Run incremental refresh job
                                                  (bronze → silver → gold)
                                                            │
                                                            ▼
                                               ┌──────────────────────┐
                                               │ 03 Complete Batch    │
                                               │  (mark as processed) │
                                               └──────────────────────┘
```

Key points:

- **Batch identity.** Every bronze row carries the `batch_id` of the landing folder it came from. Silver and gold notebooks filter on `batch_id`, so each step only touches the rows for the current batch.
- **Idempotency.** A batch is only completed after all layers succeed. A failed run can be re-run without double-loading, because the control table still shows the batch as open.
- **One batch per run.** Each run of the orchestration job handles a single batch: identify the next open batch, create its control record, run the incremental refresh job, then mark the batch complete. To work through a backlog, schedule the job or trigger it once per batch.

The design is illustrated in [`docs/images/formula1-incremental-data-processing.png`](images/formula1-incremental-data-processing.png) and [`docs/images/incremental-data-processing-medallion.png`](images/incremental-data-processing-medallion.png).

## 4. Shared helper modules

Each pipeline has a `00-common` folder with helpers loaded through `%run`:

| Module | Contents |
|---|---|
| `01.environment-config` | Catalog, schema, and volume names. The only file to change when moving to a new workspace. |
| `02.bronze-helpers` | Reusable ingestion logic: read a file, add metadata columns, write the bronze table |
| `03.silver-helpers` | Reusable cleansing and deduplication steps (incremental pipeline only) |
| `04.gold-helpers` | Reusable dimension and fact-building steps (incremental pipeline only) |

Keeping this logic in one place means each stage notebook only describes what is specific to its entity.

## 5. Governance

- All tables are **Unity Catalog managed tables**, grouped by catalog and schema.
- Landing-zone files sit in a **Unity Catalog volume**, so access is controlled with the same permission model as tables.
- The full-refresh and incremental pipelines use separate catalogs (`formula1` and `formula1_incr`) so they can run side by side without collisions.

## 6. Known trade-offs

- The Silver results notebook has three variants (`Fully-Chained`, `Step-by-Step`, and the default). They produce the same output and were kept to show different coding styles. Only one should be scheduled.
- The analytics views reference the `formula1` catalog by name. Update them if you use a different catalog.
- Workspace paths inside the Lakeflow job JSON point to the original Databricks workspace. Update them when deploying to a new workspace.
