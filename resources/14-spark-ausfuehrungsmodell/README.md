# UE 14 – Spark-Ausführungsmodell

## Lernziele

Lazy Evaluation und Actions unterscheiden, Pläne interpretieren und Partitionierung erklären.

## Relevante Begriffe und Konzepte

Transformation, Action, DAG, Job, Stage, Task, Shuffle, Partition, explain.

## Weiterführende Dokumentation

[Kapitel 4 – Spark UI](https://spark.apache.org/docs/4.0.1/api/python/user_guide/bugbusting.html), [Spark Configuration und Überblick](https://spark.apache.org/docs/4.0.1/cluster-overview.html). Eigene Ergänzung: [Ausführungsmodell](ausfuehrungsmodell.md).

Alle Apache-Spark-Links beziehen sich auf Version 4.0.1. Die Installation ist im Dev Container bereits vorgesehen; Notebook-Installationszellen nicht ausführen.

## Beispiele

- [execution_plan.py](src/python/execution_plan.py): Definiert Filter und berechnete Spalten, zeigt den formatierten Plan, löst eine count-Action aus und vergleicht Partitionszahlen.

Die Beispiele sind eigenständige Anwendungen mit main(), keine Unit Tests.

## Ausführung

Im Dev Container vom Repository-Wurzelverzeichnis aus:

```bash
python resources/14-spark-ausfuehrungsmodell/src/python/execution_plan.py
```

### Databricks Notebook

[execution_plan.ipynb](src/notebook/execution_plan.ipynb) über einen Git Folder in Databricks öffnen, Serverless Compute auswählen und die Zellen ausführen. Die SparkSession wird bereitgestellt.

Das Notebook ersetzt RDD-Partitionsabfragen durch explain() für die Repartitionierung.
