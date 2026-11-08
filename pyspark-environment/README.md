# PySpark and Databricks Connect development environment

This branch provides a Visual Studio Code Dev Container for Python and Apache Spark (PySpark) in **local mode**, plus a separate Python virtual environment for Databricks Connect.

## Requirements

- Docker-compatible container runtime
- Visual Studio Code with the **Dev Containers** extension

## Start

1. Clone the repository and check out `training-pyspark`.
2. Open the repository folder in Visual Studio Code.
3. Run **Dev Containers: Reopen in Container** from the Command Palette.
4. Wait for the image build and the `postCreateCommand` to finish.
5. Run `python pyspark-environment/smoke_test.py` in the integrated terminal.

The container includes Python 3.12, OpenJDK 17 and PySpark 4.0.1. It does not require an external Spark cluster, Hadoop installation, or cloud service.

## Local Spark

Use `SparkSession.builder.master("local[*]")` to run Spark locally. This starts Spark execution in the container and uses the available CPU cores. It is suitable for training and small data sets, but it is not a distributed multi-node cluster.

To use an interactive Python shell, run `pyspark --master 'local[*]'`.

## Databricks Connect (optional remote execution)

The image installs Databricks Connect into an isolated virtual environment at
`/opt/venvs/databricks-connect`. Local PySpark remains installed in the default
Python interpreter. Do not install both packages into the same environment.

| Mode | Python interpreter |
|---|---|
| Local PySpark | `/usr/local/bin/python` |
| Databricks Connect | `/opt/venvs/databricks-connect/bin/python` |

Select the interpreter using **Python: Select Interpreter** in VS Code (enter
the full interpreter path if necessary), or invoke it explicitly in the terminal.
The default interpreter remains local PySpark.

```bash
/opt/venvs/databricks-connect/bin/python -m pip show databricks-connect
```

The build argument DATABRICKS_CONNECT_VERSION defaults to 17.3.* (Python 3.12).
This is a provisional choice, not a verified match for the training workspace.
Adjust build.args in .devcontainer/devcontainer.json to a compatible client
version for the actual Databricks compute and rebuild the container.

Configure authentication separately using a supported Databricks authentication
method (e.g. a local Databricks configuration profile or OAuth). Never commit
credentials or tokens. The GitHub credentials used by Databricks Git Folders
are not Databricks Connect credentials.

For serverless compute, if supported by the workspace and client, configure
DATABRICKS_SERVERLESS_COMPUTE_ID=auto and the workspace authentication, then test:

```bash
/opt/venvs/databricks-connect/bin/python -c 'from databricks.connect import DatabricksSession; spark = DatabricksSession.builder.getOrCreate(); spark.range(3).show()'
```

The remote workspace must support Databricks Connect; availability in Free
Edition and the actual runtime compatibility have not been verified. Local
Spark does not require Databricks credentials. Existing local examples are
unchanged and must use the local interpreter.

After changing the Dev Container, run **Dev Containers: Rebuild Container**.
The post-create checks verify imports in both environments, not remote connectivity.

[Databricks Connect installation](https://docs.databricks.com/aws/en/dev-tools/databricks-connect/python/install)

## Notes

- The training examples and exercises can be added later; this directory only provides the environment and a smoke test.
- The original `training` branch is not changed.
- Docker must have sufficient memory available; at least 4 GB is recommended for the training environment.
