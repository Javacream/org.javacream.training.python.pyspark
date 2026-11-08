# UE 15 – Weitere Verarbeitungskonzepte

## Lernziele

Rangfolgen innerhalb von Gruppen berechnen, Cache sinnvoll nutzen und Parquet schreiben und lesen.

## Relevante Begriffe und Konzepte

Window, partitionBy, orderBy, row_number, cache, unpersist, Parquet.

## Weiterführende Dokumentation

[Kapitel 7 – Writing Data](https://spark.apache.org/docs/4.0.1/api/python/user_guide/loadandbehold.html), [Window API](https://spark.apache.org/docs/4.0.1/api/python/reference/pyspark.sql/window.html), [SQL Performance Tuning](https://spark.apache.org/docs/4.0.1/sql-performance-tuning.html).

Alle Apache-Spark-Links beziehen sich auf Version 4.0.1. Die Installation ist im Dev Container bereits vorgesehen; Notebook-Installationszellen nicht ausführen.

## Beispiele

- [window_cache_parquet.py](src/python/window_cache_parquet.py): Berechnet Ränge je Kategorie, materialisiert einen Cache durch Actions, schreibt Parquet in ein temporäres Verzeichnis, liest die Daten wieder und gibt den Cache frei.

Die Beispiele sind eigenständige Anwendungen mit main(), keine Unit Tests.

## Ausführung

Im Dev Container vom Repository-Wurzelverzeichnis aus:

```bash
python resources/15-weitere-verarbeitungskonzepte/src/python/window_cache_parquet.py
```

### Databricks Notebook

[window_cache_parquet.ipynb](src/notebook/window_cache_parquet.ipynb) über einen Git Folder in Databricks öffnen, Serverless Compute auswählen und die Zellen ausführen. Die SparkSession wird bereitgestellt.

Lokal werden Dateien in einem temporären Verzeichnis erzeugt und automatisch gelöscht. Im Notebook bleiben sie unter `/Volumes/<catalog>/<schema>/pyspark_training/15/` erhalten. Vorher ein beschreibbares Volume anlegen und den Pfad in der ersten Code-Zelle anpassen. Siehe [Dateiverarbeitung in Databricks](../databricks-dateiverarbeitung.md).

Explizites cache()/unpersist() bleibt auf das lokale Beispiel beschränkt, da Serverless diese APIs nicht unterstützt.
