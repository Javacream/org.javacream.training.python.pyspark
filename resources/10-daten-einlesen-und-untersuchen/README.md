# UE 10 – Daten einlesen und untersuchen

## Lernziele

CSV und JSON lesen, Schemas verstehen und Daten inspizieren.

## Relevante Begriffe und Konzepte

DataFrameReader, StructType, StructField, Schema-Inferenz, explizites Schema, show, printSchema.

## Weiterführende Dokumentation

[Kapitel 1 – Create/View the DataFrame](https://spark.apache.org/docs/4.0.1/api/python/user_guide/dataframes.html), [Kapitel 2 – Basic Data Types](https://spark.apache.org/docs/4.0.1/api/python/user_guide/touroftypes.html), [Kapitel 7 – Reading Data](https://spark.apache.org/docs/4.0.1/api/python/user_guide/loadandbehold.html).

Alle Apache-Spark-Links beziehen sich auf Version 4.0.1. Die Installation ist im Dev Container bereits vorgesehen; Notebook-Installationszellen nicht ausführen.

## Beispiele

- [read_csv_json.py](src/python/read_csv_json.py): Erzeugt temporäre CSV- und JSON-Dateien und liest beide mit einem expliziten Schema. Die Schema-Inferenz wird ergänzend im User Guide behandelt.

Die Beispiele sind eigenständige Anwendungen mit main(), keine Unit Tests.

## Ausführung

Im Dev Container vom Repository-Wurzelverzeichnis aus:

```bash
python resources/10-daten-einlesen-und-untersuchen/src/python/read_csv_json.py
```

### Databricks Notebook

[read_csv_json.ipynb](src/notebook/read_csv_json.ipynb) über einen Git Folder in Databricks öffnen, Serverless Compute auswählen und die Zellen ausführen. Die SparkSession wird bereitgestellt.

Lokal werden Dateien in einem temporären Verzeichnis erzeugt und automatisch gelöscht. Im Notebook bleiben sie unter `/Volumes/<catalog>/<schema>/pyspark_training/10/` erhalten. Vorher ein beschreibbares Volume anlegen und den Pfad in der ersten Code-Zelle anpassen. Siehe [Dateiverarbeitung in Databricks](../databricks-dateiverarbeitung.md).
