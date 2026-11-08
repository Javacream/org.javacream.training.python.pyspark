# UE 12 – Aggregationen

## Lernziele

Gruppierte Kennzahlen berechnen und Ergebnisse sortieren.

## Relevante Begriffe und Konzepte

groupBy, agg, count, sum, alias, orderBy.

## Weiterführende Dokumentation

[Kapitel 3 – Summarizing data](https://spark.apache.org/docs/4.0.1/api/python/user_guide/dataprep.html).

Alle Apache-Spark-Links beziehen sich auf Version 4.0.1. Die Installation ist im Dev Container bereits vorgesehen; Notebook-Installationszellen nicht ausführen.

## Beispiele

- [aggregate_sales.py](src/python/aggregate_sales.py): Gruppiert Verkäufe nach Kategorie, berechnet Anzahl und Summe und sortiert nach Umsatz.

Die Beispiele sind eigenständige Anwendungen mit main(), keine Unit Tests.

## Ausführung

Im Dev Container vom Repository-Wurzelverzeichnis aus:

```bash
python resources/12-aggregationen/src/python/aggregate_sales.py
```

### Databricks Notebook

[aggregate_sales.ipynb](src/notebook/aggregate_sales.ipynb) über einen Git Folder in Databricks öffnen, Serverless Compute auswählen und die Zellen ausführen. Die SparkSession wird bereitgestellt.
