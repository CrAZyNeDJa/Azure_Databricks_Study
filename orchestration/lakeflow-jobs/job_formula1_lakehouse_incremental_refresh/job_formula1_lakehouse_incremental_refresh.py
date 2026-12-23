# Upgrade Databricks SDK to the latest version and restart Python to see updated packages
%pip install --upgrade databricks-sdk==0.70.0
%restart_python

from databricks.sdk.service.jobs import JobSettings as Job


job_formula1_lakehouse_incremental_refresh = Job.from_dict(
    {
        "name": "job_formula1_lakehouse_incremental_refresh",
        "tasks": [
            {
                "task_key": "01_ingest_circuits_file",
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/javokhirkhalimov00@gmail.com/databricks-course/databricks-course-v2/formula1-project-incremental-load/bronze/Ingest Circuits File",
                    "source": "WORKSPACE",
                },
                "job_cluster_key": "01_ingest_circuits_file_cluster",
            },
            {
                "task_key": "01_transform_circuits_data",
                "depends_on": [
                    {
                        "task_key": "01_ingest_circuits_file",
                    },
                ],
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/javokhirkhalimov00@gmail.com/databricks-course/databricks-course-v2/formula1-project-incremental-load/silver/01. Transform Circuits Data",
                    "source": "WORKSPACE",
                },
                "job_cluster_key": "01_ingest_circuits_file_cluster",
            },
            {
                "task_key": "02_ingest_races_file",
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/javokhirkhalimov00@gmail.com/databricks-course/databricks-course-v2/formula1-project-incremental-load/bronze/Ingest Races File",
                    "source": "WORKSPACE",
                },
                "job_cluster_key": "01_ingest_circuits_file_cluster",
            },
            {
                "task_key": "02_transform_races_data",
                "depends_on": [
                    {
                        "task_key": "02_ingest_races_file",
                    },
                ],
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/javokhirkhalimov00@gmail.com/databricks-course/databricks-course-v2/formula1-project-incremental-load/silver/02. Transform Races Data",
                    "source": "WORKSPACE",
                },
                "job_cluster_key": "01_ingest_circuits_file_cluster",
            },
            {
                "task_key": "01_Build_Races_Dimension",
                "depends_on": [
                    {
                        "task_key": "01_transform_circuits_data",
                    },
                    {
                        "task_key": "02_transform_races_data",
                    },
                ],
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/javokhirkhalimov00@gmail.com/databricks-course/databricks-course-v2/formula1-project-incremental-load/gold/01. Build Races Dimension",
                    "source": "WORKSPACE",
                },
                "job_cluster_key": "01_ingest_circuits_file_cluster",
            },
            {
                "task_key": "03_ingest_constructors_file",
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/javokhirkhalimov00@gmail.com/databricks-course/databricks-course-v2/formula1-project-incremental-load/bronze/Ingest Constructors File",
                    "source": "WORKSPACE",
                },
                "job_cluster_key": "01_ingest_circuits_file_cluster",
            },
            {
                "task_key": "03_transform_constructors_data",
                "depends_on": [
                    {
                        "task_key": "03_ingest_constructors_file",
                    },
                ],
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/javokhirkhalimov00@gmail.com/databricks-course/databricks-course-v2/formula1-project-incremental-load/silver/03. Transform Constructors Data",
                    "source": "WORKSPACE",
                },
                "job_cluster_key": "01_ingest_circuits_file_cluster",
            },
            {
                "task_key": "04_ingest_drivers_file",
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/javokhirkhalimov00@gmail.com/databricks-course/databricks-course-v2/formula1-project-incremental-load/bronze/Ingest Drivers File",
                    "source": "WORKSPACE",
                },
                "job_cluster_key": "01_ingest_circuits_file_cluster",
            },
            {
                "task_key": "04_transform_drivers_data",
                "depends_on": [
                    {
                        "task_key": "04_ingest_drivers_file",
                    },
                ],
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/javokhirkhalimov00@gmail.com/databricks-course/databricks-course-v2/formula1-project-incremental-load/silver/04. Transform Drivers Data",
                    "source": "WORKSPACE",
                },
                "job_cluster_key": "01_ingest_circuits_file_cluster",
            },
            {
                "task_key": "05_ingest_results_file",
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/javokhirkhalimov00@gmail.com/databricks-course/databricks-course-v2/formula1-project-incremental-load/bronze/Ingest Results File",
                    "source": "WORKSPACE",
                },
                "job_cluster_key": "01_ingest_circuits_file_cluster",
            },
            {
                "task_key": "05_transform_results_data",
                "depends_on": [
                    {
                        "task_key": "05_ingest_results_file",
                    },
                ],
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/javokhirkhalimov00@gmail.com/databricks-course/databricks-course-v2/formula1-project-incremental-load/silver/05. Transform Results Data",
                    "source": "WORKSPACE",
                },
                "job_cluster_key": "01_ingest_circuits_file_cluster",
            },
            {
                "task_key": "06_ingest_sprints_file",
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/javokhirkhalimov00@gmail.com/databricks-course/databricks-course-v2/formula1-project-incremental-load/bronze/Ingest Sprints File",
                    "source": "WORKSPACE",
                },
                "job_cluster_key": "01_ingest_circuits_file_cluster",
            },
            {
                "task_key": "06_transform_sprints_data",
                "depends_on": [
                    {
                        "task_key": "06_ingest_sprints_file",
                    },
                ],
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/javokhirkhalimov00@gmail.com/databricks-course/databricks-course-v2/formula1-project-incremental-load/silver/06.Transform Sprints Data",
                    "source": "WORKSPACE",
                },
                "job_cluster_key": "01_ingest_circuits_file_cluster",
            },
            {
                "task_key": "04_Build_Results_Fact",
                "depends_on": [
                    {
                        "task_key": "05_transform_results_data",
                    },
                    {
                        "task_key": "06_transform_sprints_data",
                    },
                ],
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/javokhirkhalimov00@gmail.com/databricks-course/databricks-course-v2/formula1-project-incremental-load/gold/Build Result Fact",
                    "source": "WORKSPACE",
                },
                "job_cluster_key": "01_ingest_circuits_file_cluster",
            },
            {
                "task_key": "Build_Nationality_Region_Reference",
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/javokhirkhalimov00@gmail.com/databricks-course/databricks-course-v2/formula1-project-incremental-load/gold/Build Nationality Region Reference",
                    "source": "WORKSPACE",
                },
                "job_cluster_key": "01_ingest_circuits_file_cluster",
            },
            {
                "task_key": "02_Build_Constructors_Dimension",
                "depends_on": [
                    {
                        "task_key": "03_transform_constructors_data",
                    },
                    {
                        "task_key": "Build_Nationality_Region_Reference",
                    },
                ],
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/javokhirkhalimov00@gmail.com/databricks-course/databricks-course-v2/formula1-project-incremental-load/gold/02. Build Constructors Dimension",
                    "source": "WORKSPACE",
                },
                "job_cluster_key": "01_ingest_circuits_file_cluster",
            },
            {
                "task_key": "03_Build_Drivers_Dimension",
                "depends_on": [
                    {
                        "task_key": "04_transform_drivers_data",
                    },
                    {
                        "task_key": "Build_Nationality_Region_Reference",
                    },
                ],
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/javokhirkhalimov00@gmail.com/databricks-course/databricks-course-v2/formula1-project-incremental-load/gold/03. Build Drivers Dimension",
                    "source": "WORKSPACE",
                },
                "job_cluster_key": "01_ingest_circuits_file_cluster",
            },
        ],
        "job_clusters": [
            {
                "job_cluster_key": "01_ingest_circuits_file_cluster",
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
        "queue": {
            "enabled": True,
        },
    }
)

from databricks.sdk import WorkspaceClient

w = WorkspaceClient()
w.jobs.reset(new_settings=job_formula1_lakehouse_incremental_refresh, job_id=528694725335805)
# or create a new job using: w.jobs.create(**job_formula1_lakehouse_incremental_refresh.as_shallow_dict())
