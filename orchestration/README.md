# Orchestration: Lakeflow Jobs

Each folder holds one Databricks Lakeflow Job. The `.json` file is the job definition you can paste into the Jobs UI (**Create job → JSON (Code)**). The `.py` file builds the same job with the Databricks SDK, so you can version and redeploy it from code.

| Job | Purpose | Tasks |
|---|---|---|
| `job_formula1_lakehouse_full_refresh` | Rebuilds the full-refresh pipeline from all source files | Bronze ingest → Silver transforms → Gold dimensions, fact, and reference data |
| `job_formula1_lakehouse_incremental_refresh` | Processes the open batch through bronze, silver, and gold | Bronze ingest → Silver MERGE → Gold MERGE, all filtered by `batch_id` |
| `job_formula1_incremental_batch_orchestration` | Parent job for the incremental pipeline. Handles one batch per run. | `01_Identify_Next_Batch` → condition (`has_batch = true`) → `02_Create_New_Batch` → `run_job_formula1_lakehouse_incremental_refresh` → `03_Complete_Batch` |

## How the incremental orchestration works

1. **Identify** the next batch folder that is not yet completed in `control.batch_control`, and publish `has_batch` as a task value.
2. **Condition.** If `has_batch` is `false`, the job ends with nothing to do.
3. **Create** the batch record so the run is tracked.
4. **Run** the incremental refresh job as a child job.
5. **Complete** the batch. This only runs after the child job succeeds, so a failed load stays open for retry.

## Before you deploy

The JSON files contain **workspace paths** from the original Databricks environment, such as `/Workspace/Users/<user>/databricks-course/...`. Replace them with the path where you cloned this repository (see [setup guide](../docs/setup-guide.md#5-deploy-the-orchestration-jobs)). The SDK `.py` files contain the same paths.

The `.py` files also pin `databricks-sdk==0.70.0`. Update that version if your workspace requires a newer SDK.
