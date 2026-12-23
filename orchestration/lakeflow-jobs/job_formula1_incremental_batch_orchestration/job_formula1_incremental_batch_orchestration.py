# Upgrade Databricks SDK to the latest version and restart Python to see updated packages
%pip install --upgrade databricks-sdk==0.70.0
%restart_python

from databricks.sdk.service.jobs import JobSettings as Job


job_formula1_incremental_batch_orchestration = Job.from_dict(
    {
        "name": "job_formula1_incremental_batch_orchestration",
        "tasks": [
            {
                "task_key": "01_Identify_Next_Batch",
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/javokhirkhalimov00@gmail.com/databricks-course/databricks-course-v2/formula1-project-incremental-load/01. Identify Next Batch",
                    "source": "WORKSPACE",
                },
                "environment_key": "01_Identify_Next_Batch_environment",
            },
            {
                "task_key": "Is_there_a_batch_to_process",
                "depends_on": [
                    {
                        "task_key": "01_Identify_Next_Batch",
                    },
                ],
                "condition_task": {
                    "op": "EQUAL_TO",
                    "left": "{{tasks.01_Identify_Next_Batch.values.has_batch}}",
                    "right": "true",
                },
            },
            {
                "task_key": "02_Create_New_Batch",
                "depends_on": [
                    {
                        "task_key": "Is_there_a_batch_to_process",
                        "outcome": "true",
                    },
                ],
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/javokhirkhalimov00@gmail.com/databricks-course/databricks-course-v2/formula1-project-incremental-load/Create New Batch",
                    "base_parameters": {
                        "p_batch_id": "{{tasks.01_Identify_Next_Batch.values.p_batch_id}}",
                    },
                    "source": "WORKSPACE",
                },
                "environment_key": "01_Identify_Next_Batch_environment",
            },
            {
                "task_key": "run_job_formula1_lakehouse_incremental_refresh",
                "depends_on": [
                    {
                        "task_key": "02_Create_New_Batch",
                    },
                ],
                "run_job_task": {
                    "job_id": 528694725335805,
                    "job_parameters": {
                        "p_batch_id": "{{tasks.01_Identify_Next_Batch.values.p_batch_id}}",
                    },
                },
            },
            {
                "task_key": "03_Complete_Batch",
                "depends_on": [
                    {
                        "task_key": "run_job_formula1_lakehouse_incremental_refresh",
                    },
                ],
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/javokhirkhalimov00@gmail.com/databricks-course/databricks-course-v2/formula1-project-incremental-load/Complete Batch",
                    "base_parameters": {
                        "p_batch_id": "{{tasks.01_Identify_Next_Batch.values.p_batch_id}}",
                    },
                    "source": "WORKSPACE",
                },
                "environment_key": "01_Identify_Next_Batch_environment",
            },
        ],
        "job_clusters": [
            {
                "job_cluster_key": "Orchestration_Job_Cluster",
                "new_cluster": {
                    "cluster_name": "",
                    "spark_version": "17.3.x-scala2.13",
                    "spark_conf": {
                        "spark.master": "local[*, 4]",
                        "spark.databricks.cluster.profile": "singleNode",
                    },
                    "azure_attributes": {
                        "first_on_demand": 1,
                        "availability": "SPOT_WITH_FALLBACK_AZURE",
                        "spot_bid_max_price": -1,
                    },
                    "node_type_id": "Standard_D4ds_v4",
                    "custom_tags": {
                        "ResourceClass": "SingleNode",
                    },
                    "enable_elastic_disk": True,
                    "data_security_mode": "SINGLE_USER",
                    "runtime_engine": "STANDARD",
                    "num_workers": 0,
                },
            },
        ],
        "tags": {
            "ResourceClass": "SingleNode",
        },
        "queue": {
            "enabled": True,
        },
        "environments": [
            {
                "environment_key": "01_Identify_Next_Batch_environment",
                "spec": {
                    "environment_version": "5",
                },
            },
        ],
        "performance_target": "PERFORMANCE_OPTIMIZED",
    }
)

from databricks.sdk import WorkspaceClient

w = WorkspaceClient()
w.jobs.reset(new_settings=job_formula1_incremental_batch_orchestration, job_id=370022695985948)
# or create a new job using: w.jobs.create(**job_formula1_incremental_batch_orchestration.as_shallow_dict())
