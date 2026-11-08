# UE 11 – DataFrame-Transformationen

## Lernziele

Spalten auswählen, Zeilen filtern, berechnete Spalten erzeugen und fehlende Werte behandeln.

## Relevante Begriffe und Konzepte

select, filter, withColumn, Column, when, otherwise, coalesce, NULL.

## Weiterführende Dokumentation

[Kapitel 3 – Clean data und Transform data](https://spark.apache.org/docs/4.0.1/api/python/user_guide/dataprep.html). Die dort enthaltene Installation einer Entwicklungsversion überspringen; UDFs sind optional.

Alle Apache-Spark-Links beziehen sich auf Version 4.0.1. Die Installation ist im Dev Container bereits vorgesehen; Notebook-Installationszellen nicht ausführen.

## Beispiele

- [transform_people.py](src/python/transform_people.py): Ersetzt fehlende Alterswerte zu Demonstrationszwecken durch 0, erzeugt eine Kategorie und filtert Erwachsene. In realen Daten ist die Ersatzwertstrategie fachlich zu prüfen.

Die Beispiele sind eigenständige Anwendungen mit main(), keine Unit Tests.

## Ausführung

Im Dev Container vom Repository-Wurzelverzeichnis aus:

```bash
python resources/11-dataframe-transformationen/src/python/transform_people.py
```

### Databricks Notebook

[transform_people.ipynb](src/notebook/transform_people.ipynb) über einen Git Folder in Databricks öffnen, Serverless Compute auswählen und die Zellen ausführen. Die SparkSession wird bereitgestellt.
