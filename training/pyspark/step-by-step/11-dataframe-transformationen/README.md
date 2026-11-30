# Block 11 – DataFrame-Transformationen

## Motivation

Rohdaten müssen häufig bereinigt, eingeschränkt und um berechnete Merkmale ergänzt werden. Beispielsweise sollen nur gültige Bestellungen ausgewertet und Nettobeträge in Bruttobeträge umgerechnet werden.

## Lernziele

Spalten auswählen, Zeilen filtern, berechnete Spalten erzeugen und fehlende Werte behandeln.

## Grundlagen und relevante Begriffe

Projektion wählt Spalten aus, Selektion filtert Zeilen. Transformationen erzeugen einen neuen DataFrame; der ursprüngliche bleibt unverändert. Spaltenausdrücke beschreiben Berechnungen, die Spark verteilt ausführen kann.

| Methode / Begriff | Bedeutung |
|---|---|
| select | Spalten und Ausdrücke auswählen |
| filter / where | Zeilen anhand einer Bedingung auswählen |
| withColumn | Spalte ergänzen oder ersetzen |
| Column | Ausdruck für eine Spalte |
| when / otherwise | Bedingte Berechnung |
| coalesce | Ersten nicht fehlenden Ausdruck wählen |
| NULL | Fehlender oder unbekannter Wert |

## Programmierung mit PySpark

```python
from pyspark.sql import functions as F

result = (sales.filter(F.col("amount").isNotNull())
          .select("category", "amount")
          .withColumn("gross", F.col("amount") * 1.19)
          .withColumn("size", F.when(F.col("amount") >= 100, "large")
                      .otherwise("small")))
result.show()
```

Für fehlende Werte stehen beispielsweise isNull(), isNotNull(), dropna() und fillna() zur Verfügung.

## Hinweise für die Praxis

NULL ist weder 0 noch ein leerer String. Ein fehlender Umsatz ist nicht automatisch ein Umsatz von null Euro. Ersatzwerte müssen fachlich begründet sein. Vergleiche mit NULL benötigen isNull() bzw. isNotNull(); mehrere Spaltenbedingungen werden mit & oder | und Klammern kombiniert. Bevorzuge eingebaute Spark-Funktionen gegenüber Python-UDFs, sofern diese die Aufgabe lösen.

## Beispiele und Notebooks

- [transform_people.py](src/python/transform_people.py): Ersetzt fehlende Alterswerte zu Demonstrationszwecken durch 0, erzeugt eine Kategorie und filtert Erwachsene. In realen Daten ist die Ersatzwertstrategie fachlich zu prüfen.

## Ausführung

Allgemeine Hinweise: [Trainingsmaterialien](../README.md).

Im Dev Container vom Repository-Wurzelverzeichnis aus:

```bash
python training/pyspark/step-by-step/11-dataframe-transformationen/src/python/transform_people.py
```

### Databricks Notebook

[transform_people.ipynb](src/notebook/transform_people.ipynb) über einen Git Folder in Databricks öffnen, Serverless Compute auswählen und die Zellen ausführen. Die SparkSession wird bereitgestellt.

## Weiterführende Dokumentation

[Kapitel 3 – Clean data und Transform data](https://spark.apache.org/docs/4.0.1/api/python/user_guide/dataprep.html). Die dort enthaltene Installation einer Entwicklungsversion überspringen; UDFs sind optional.
