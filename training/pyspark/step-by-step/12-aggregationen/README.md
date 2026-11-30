# Block 12 – Aggregationen

## Motivation

Aus einzelnen Verkäufen entstehen Kennzahlen wie Gesamtumsatz, durchschnittlicher Bestellwert und Anzahl der Bestellungen je Kategorie.

## Lernziele

Gruppierte Kennzahlen berechnen und Ergebnisse sortieren.

## Grundlagen und relevante Begriffe

Eine Aggregation fasst mehrere Zeilen zusammen. Ohne Gruppierung entsteht eine Kennzahl für den gesamten Bestand; mit Gruppierung eine Kennzahl je Gruppe.

| Kategorie | Umsatz |
|---|---:|
| Bücher | 20 |
| Elektronik | 150 |
| Bücher | 30 |
| Elektronik | 250 |
| Bücher | 40 |

Nach Gruppierung:

| Kategorie | Anzahl | Gesamtumsatz |
|---|---:|---:|
| Bücher | 3 | 90 |
| Elektronik | 2 | 400 |

| Methode | Bedeutung |
|---|---|
| groupBy | Gruppen bilden |
| agg | Eine oder mehrere Kennzahlen berechnen |
| count | Anzahl |
| sum / avg | Summe / Durchschnitt |
| min / max | Kleinster / größter Wert |
| alias | Ergebnisspalte benennen |
| orderBy | Ergebnis sortieren |

## Programmierung mit PySpark

```python
from pyspark.sql import functions as F

sales.groupBy("category").agg(
    F.count("*").alias("count"),
    F.sum("amount").alias("total"),
    F.avg("amount").alias("average")
).orderBy(F.desc("total")).show()
```

Mit sales.agg(...) wird ohne Gruppierung aggregiert. groupBy("category", "region") bildet Gruppen anhand zweier Merkmale, sofern beide Spalten vorhanden sind.

## Hinweise für die Praxis

count("*") zählt alle Zeilen, count("amount") nur Zeilen mit nicht fehlendem Betrag. sum und avg ignorieren NULL; bei ausschließlich fehlenden Werten liefern sie NULL. Ein Durchschnitt über Gruppendurchschnitte ist ohne Gewichtung häufig falsch. Prüfe außerdem, ob die Ausgangsdaten Duplikate enthalten.

## Beispiele und Notebooks

- [aggregate_sales.py](src/python/aggregate_sales.py): Gruppiert Verkäufe nach Kategorie, berechnet Anzahl und Summe und sortiert nach Umsatz.

## Ausführung

Allgemeine Hinweise: [Trainingsmaterialien](../README.md).

Im Dev Container vom Repository-Wurzelverzeichnis aus:

```bash
python training/pyspark/step-by-step/12-aggregationen/src/python/aggregate_sales.py
```

### Databricks Notebook

[aggregate_sales.ipynb](src/notebook/aggregate_sales.ipynb) über einen Git Folder in Databricks öffnen, Serverless Compute auswählen und die Zellen ausführen. Die SparkSession wird bereitgestellt.

## Weiterführende Dokumentation

[Kapitel 3 – Summarizing data](https://spark.apache.org/docs/4.0.1/api/python/user_guide/dataprep.html).
