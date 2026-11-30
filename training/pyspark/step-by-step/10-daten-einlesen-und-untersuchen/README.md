# Block 10 – Daten einlesen und untersuchen

## Motivation

Vor jeder Analyse muss geklärt werden, welche Daten vorliegen und ob sie verlässlich sind. Eine explorative Datenanalyse (EDA) beginnt mit Struktur, Umfang, Wertebereichen und fehlenden Werten.

## Lernziele

CSV und JSON lesen, Schemas verstehen und eine explorative Datenanalyse durchführen: Dimensionen, Datentypen und deskriptive Statistik.

## Grundlagen und relevante Begriffe

CSV speichert tabellarische Daten als getrennte Textfelder. JSON kann zusätzlich verschachtelte Objekte und Listen enthalten. Spark liest standardmäßig JSON Lines (ein Objekt je Zeile); mehrzeilige JSON-Dokumente benötigen gegebenenfalls multiLine.

| Begriff | Bedeutung |
|---|---|
| DataFrameReader | Schnittstelle zum Lesen von Daten |
| Schema | Spaltennamen und Datentypen |
| StructType / StructField | Programmatische Definition eines Schemas bzw. Felds |
| Schema-Inferenz | Automatische Ermittlung von Typen |
| Explizites Schema | Vorgegebene Struktur, reproduzierbar und kontrollierbar |

Eine CSV-Spalte mit Postleitzahlen sollte beispielsweise Text bleiben, damit führende Nullen erhalten bleiben.

## Programmierung mit PySpark

```python
sales = spark.read.option("header", True).schema(
    "category STRING, amount DOUBLE"
).csv("sales.csv")
sales.printSchema()
sales.show(10)
print(sales.count())
sales.describe().show()
```

Der Pfad ist exemplarisch; die ausführbaren Beispiele erzeugen ihre Eingabedateien selbst.

### Exploration: Vergleich mit Pandas

| Untersuchung | Pandas | PySpark |
|---|---|---|
| Vorschau | df.head(10) | df.head(10), df.show(10), df.limit(10) |
| Zeilen | len(df) | df.count() |
| Spalten | len(df.columns) | len(df.columns) |
| Dimensionen | df.shape | (df.count(), len(df.columns)) |
| Spaltennamen | df.columns | df.columns |
| Datentypen | df.dtypes | df.dtypes |
| Struktur | df.info() | df.printSchema(), df.schema |
| Statistik | df.describe() | df.describe(), df.summary() |

printSchema zeigt die deklarierte Nullbarkeit, nicht die tatsächliche Anzahl fehlender Werte. Spark besitzt kein direktes Äquivalent zu Pandas info() oder shape. describe liefert count, mean, stddev, min und max; summary ergänzt approximative Quartile. Die Statistik bezieht sich auf vorhandene Werte. Fehlende Werte, Häufigkeiten und Duplikate werden später vertieft.

### Beispiel für ein kompaktes Datenprofil

```python
row_count = sales.count()
print("Shape:", (row_count, len(sales.columns)))
print(sales.dtypes)
sales.printSchema()
sales.summary().show()
```

Metadaten wie Spaltennamen und Schema erfordern normalerweise keinen vollständigen Scan. count ist eine Action; describe und summary liefern DataFrames, deren Berechnung erst bei einer Action erfolgt. Mehrere Actions können erneute Scans auslösen. Vorschauen ohne explizite Sortierung haben keine garantierte Reihenfolge.

## Hinweise für die Praxis

Prüfe Trennzeichen, Kopfzeile, Zeichencodierung, Dezimalformat, fehlende Werte und unplausible Werte. Automatische Typ-Erkennung ist bequem, aber nicht immer fachlich richtig. Ein explizites Schema ersetzt keine Qualitätsprüfung. count() und describe() können bei großen Datenbeständen aufwendig sein.

## Beispiele und Notebooks

- [read_csv_json.py](src/python/read_csv_json.py): Erzeugt temporäre CSV- und JSON-Dateien und liest beide mit einem expliziten Schema. Beide Varianten enthalten dieselben Explorationsschritte. Die CSV-Beispieldaten enthalten bewusst eine fehlende Altersangabe und eine doppelte Zeile. Die Schema-Inferenz wird ergänzend im User Guide behandelt.

## Ausführung

Allgemeine Hinweise: [Trainingsmaterialien](../README.md).

Im Dev Container vom Repository-Wurzelverzeichnis aus:

```bash
python training/pyspark/step-by-step/10-daten-einlesen-und-untersuchen/src/python/read_csv_json.py
```

### Databricks Notebook

[read_csv_json.ipynb](src/notebook/read_csv_json.ipynb) über einen Git Folder in Databricks öffnen, Serverless Compute auswählen und die Zellen ausführen. Die SparkSession wird bereitgestellt.

Lokal werden Dateien in einem temporären Verzeichnis erzeugt und automatisch gelöscht. Im Notebook bleiben sie unter `/Volumes/<catalog>/<schema>/pyspark_training/10/` erhalten. Vorher ein beschreibbares Volume anlegen und den Pfad in der ersten Code-Zelle anpassen. Siehe [Dateiverarbeitung in Databricks](../databricks-dateiverarbeitung.md).

### Exploration einer vorhandenen Databricks-Tabelle

[explore_nyctaxi.ipynb](src/notebook/explore_nyctaxi.ipynb) demonstriert die erste Exploration eines realistischen Datenbestands aus `samples.nyctaxi.trips`: Tabellenzugriff mit spark.table und spark.sql, Vorschau, Dimensionen, Schema, describe und summary sowie Fragen zur Interpretation. Das Notebook benötigt kein Volume, sondern nur Serverless Compute und Lesezugriff auf die Tabelle. Bearbeitungszeit: ca. 10–15 Minuten.

## Weiterführende Dokumentation

[Kapitel 1 – Create/View the DataFrame](https://spark.apache.org/docs/4.0.1/api/python/user_guide/dataframes.html), [Kapitel 2 – Basic Data Types](https://spark.apache.org/docs/4.0.1/api/python/user_guide/touroftypes.html), [Kapitel 7 – Reading Data](https://spark.apache.org/docs/4.0.1/api/python/user_guide/loadandbehold.html).
