# Block 15 – Weitere Verarbeitungskonzepte

## Motivation

Analysen benötigen häufig Rangfolgen innerhalb von Kategorien, wiederholte Auswertungen derselben Daten und effiziente Speicherung von Zwischenergebnissen.

## Lernziele

Rangfolgen innerhalb von Gruppen berechnen, Cache sinnvoll nutzen und Parquet schreiben und lesen.

## Grundlagen und relevante Begriffe

### Window Functions

Anders als groupBy reduzieren Window Functions die Zeilenzahl nicht. Sie berechnen zusätzliche Werte pro Zeile innerhalb einer Gruppe, etwa Umsatzrang, laufende Summe oder vorherigen Messwert.

| Begriff | Bedeutung |
|---|---|
| Window.partitionBy | Fachliche Gruppen definieren |
| orderBy | Reihenfolge innerhalb der Gruppe |
| row_number | Fortlaufende Nummer |
| rank | Rang mit gleichen Rängen bei Gleichstand |
| lag | Wert einer vorherigen Zeile |

### Caching

cache() markiert einen DataFrame zur Wiederverwendung; eine Action materialisiert die benötigten Daten. unpersist() gibt den Cache frei. Das ist bei mehrfach verwendeten, teuren Berechnungen sinnvoll.

### Parquet

Parquet ist ein spaltenorientiertes Dateiformat mit Schema und Kompression. Anders als CSV ermöglicht es typisierte Speicherung und effizientes Lesen ausgewählter Spalten.

## Programmierung mit PySpark

```python
from pyspark.sql import Window, functions as F

w = Window.partitionBy("category").orderBy(F.desc("amount"))
sales.withColumn("position", F.row_number().over(w)).show()
```

Bei Gleichstand sollte für reproduzierbare row_number-Ergebnisse ein eindeutiges zusätzliches Sortiermerkmal verwendet werden.

```python
# Nur in einer Umgebung mit Cache-Unterstützung
cached = sales.cache()
cached.count()
cached.unpersist()
```

```python
# path bezeichnet einen beschreibbaren Speicherort
sales.write.mode("overwrite").parquet(path)
restored = spark.read.parquet(path)
```

## Hinweise für die Praxis

Window-Berechnungen können Sortierung und Shuffle erfordern. Caching verbraucht Ressourcen und lohnt sich nicht für jeden DataFrame; im Serverless-Beispiel wird explizites Caching ausgelassen. overwrite ersetzt vorhandene Daten am Zielpfad. Parquet ist für analytische Verarbeitung geeignet, aber nicht direkt als Textdatei lesbar.

## Beispiele und Notebooks

- [window_cache_parquet.py](src/python/window_cache_parquet.py): Berechnet Ränge je Kategorie, materialisiert einen Cache durch Actions, schreibt Parquet in ein temporäres Verzeichnis, liest die Daten wieder und gibt den Cache frei.

## Ausführung

Allgemeine Hinweise: [Trainingsmaterialien](../README.md).

Im Dev Container vom Repository-Wurzelverzeichnis aus:

```bash
python training/pyspark/step-by-step/15-weitere-verarbeitungskonzepte/src/python/window_cache_parquet.py
```

### Databricks Notebook

[window_cache_parquet.ipynb](src/notebook/window_cache_parquet.ipynb) über einen Git Folder in Databricks öffnen, Serverless Compute auswählen und die Zellen ausführen. Die SparkSession wird bereitgestellt.

Lokal werden Dateien in einem temporären Verzeichnis erzeugt und automatisch gelöscht. Im Notebook bleiben sie unter `/Volumes/<catalog>/<schema>/pyspark_training/15/` erhalten. Vorher ein beschreibbares Volume anlegen und den Pfad in der ersten Code-Zelle anpassen. Siehe [Dateiverarbeitung in Databricks](../databricks-dateiverarbeitung.md).

Explizites cache()/unpersist() bleibt auf das lokale Beispiel beschränkt, da Serverless diese APIs nicht unterstützt.

## Weiterführende Dokumentation

[Kapitel 7 – Writing Data](https://spark.apache.org/docs/4.0.1/api/python/user_guide/loadandbehold.html), [Window API](https://spark.apache.org/docs/4.0.1/api/python/reference/pyspark.sql/window.html), [SQL Performance Tuning](https://spark.apache.org/docs/4.0.1/sql-performance-tuning.html).
