# UE 16 – Abschlussübung

## Lernziele

Die bisher erlernten Schritte zu einer ETL-Pipeline verbinden.

## Relevante Begriffe und Konzepte

Extract, Transform, Load, Schema, Datenqualität, Join, Aggregation, Parquet.

## Weiterführende Dokumentation

[Kapitel 3 – Datenverarbeitung](https://spark.apache.org/docs/4.0.1/api/python/user_guide/dataprep.html), [Kapitel 7 – Daten lesen und schreiben](https://spark.apache.org/docs/4.0.1/api/python/user_guide/loadandbehold.html). Die konkrete Teilnehmeraufgabe erstellt der Trainer separat.

Alle Apache-Spark-Links beziehen sich auf Version 4.0.1. Die Installation ist im Dev Container bereits vorgesehen; Notebook-Installationszellen nicht ausführen.

## Beispiele

- [etl_pipeline.py](src/python/etl_pipeline.py): Referenzanwendung: erzeugt CSV und JSON, liest mit expliziten Schemas, filtert fehlende Beträge, aggregiert Bestellungen, verbindet Personen und schreibt Parquet. Temporäre Dateien werden am Ende gelöscht.

Die Beispiele sind eigenständige Anwendungen mit main(), keine Unit Tests.

## Ausführung

Im Dev Container vom Repository-Wurzelverzeichnis aus:

```bash
python resources/16-abschlussuebung/src/python/etl_pipeline.py
```

### Databricks Notebook

[etl_pipeline.ipynb](src/notebook/etl_pipeline.ipynb) über einen Git Folder in Databricks öffnen, Serverless Compute auswählen und die Zellen ausführen. Die SparkSession wird bereitgestellt.

Lokal werden Dateien in einem temporären Verzeichnis erzeugt und automatisch gelöscht. Im Notebook bleiben sie unter `/Volumes/<catalog>/<schema>/pyspark_training/16/` erhalten. Vorher ein beschreibbares Volume anlegen und den Pfad in der ersten Code-Zelle anpassen. Siehe [Dateiverarbeitung in Databricks](../databricks-dateiverarbeitung.md).
