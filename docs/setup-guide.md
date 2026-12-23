# Setup Guide

This guide deploys the project to an Azure Databricks workspace with Unity Catalog enabled.

## Prerequisites

- An Azure Databricks workspace with **Unity Catalog** enabled
- Permission to create catalogs, schemas, and volumes (or an admin to create them)
- Permission to create Lakeflow Jobs and dashboards
- Access to this repository (GitHub)

## 1. Clone the repository into Databricks

1. In the workspace, go to **Workspace → Users → (your user) → Create → Git folder**.
2. Paste the repository URL and create the folder.

## 2. Configure the environment

Each pipeline reads its names from `00-common/01.environment-config.py`.

| Pipeline | File |
|---|---|
| Full refresh | `notebooks/02-formula1-full-refresh/00-common/01.environment-config.py` |
| Incremental | `notebooks/03-formula1-incremental-load/00-common/01.environment-config.py` |

Set `catalog_name`, the schema names, and `landing_folder_path` to match your workspace. The default landing path is `/Volumes/<catalog>/landing/files`.

## 3. Create the landing volume and upload data

1. Create a volume named `files` in schema `landing` of your catalog.
2. Upload one batch folder from `data/landing-zone/` (for example `2025-01/`) into the volume.

For the incremental pipeline, upload batches one at a time, in order, so the orchestration job processes them in sequence.

## 4. Run the setup notebooks

Run `01-setup/01.Setup Project Environment` in the pipeline you want to use. It creates the schemas. For the incremental pipeline, also run `01-setup/02.Setup Batch Events` and `06-orchestration/00.Create Control Tables`.

## 5. Deploy the orchestration jobs

1. Open **Workflows → Jobs → Create job**.
2. Switch to the **JSON (Code)** view.
3. Paste the contents of a file from `orchestration/lakeflow-jobs/<job-name>/<job-name>.json`.
4. Update any workspace paths to match where you cloned the repo, then save.

Run the job, or the orchestration job for the incremental pipeline, to load data.

## 6. Import the dashboards

1. Open **Dashboards → Create → Import**.
2. Upload a file from `dashboards/`. Start with `formula1-analytics-dashboard.lvdash.json`.
3. Confirm the dataset points at your catalog's `gold` views.

## Troubleshooting

| Symptom | Likely cause |
|---|---|
| `TABLE_OR_VIEW_NOT_FOUND` on a bronze table | The setup notebook has not run, or the catalog name in `environment-config` is wrong |
| `%run` cannot find a helper | The notebook was moved out of its pipeline folder. Keep `00-common` as a sibling of the stage folders. |
| Image links broken in notebook markdown | Diagrams live in `docs/images/`. Relative links must point to that folder from each notebook. |
| Incremental job exits with "no batch to process" | All landing-zone batches are already completed in `control.batch_control` |
