# Block 09 – Spark-Grundlagen

## Motivation

Datenanalysten arbeiten mit Tabellen, deren Umfang von wenigen Zeilen bis zu Milliarden Datensätzen reicht. Pandas verarbeitet Daten normalerweise im Speicher eines Rechners. Spark kann die Arbeit auf mehrere Prozesse und Rechner verteilen. Für kleine Datenmengen ist Pandas oft einfacher; Spark lohnt sich insbesondere bei großen Datenmengen und wiederholbaren Verarbeitungspipelines. Databricks stellt eine verwaltete Plattform zur Ausführung solcher Anwendungen bereit.

## Lernziele

Spark-Architektur sowie lokale und entfernte Ausführung erklären; eine SparkSession erzeugen und erste Ergebnisse abrufen.

## Grundlagen und relevante Begriffe

Ein DataFrame ähnelt einer Excel-Tabelle: Zeilen repräsentieren Beobachtungen, Spalten deren Eigenschaften. Anders als in Excel werden Berechnungen als Programm formuliert. Ein Spark DataFrame beschreibt eine verteilbare Berechnung; ein Pandas DataFrame enthält lokal verfügbare Daten.

| Begriff | Bedeutung |
|---|---|
| SparkSession | Einstiegspunkt für DataFrames und SQL |
| Driver | Koordiniert die Berechnung |
| Executor | Führt Teilaufgaben aus |
| Cluster Manager | Verwaltet Rechenressourcen |
| Partition | Teilmenge eines Datenbestands |
| Action | Fordert ein Ergebnis an, etwa count() |

Die [Spark-Architektur](spark-architektur.md) erläutert diese Komponenten ausführlicher.

### Visualisierung

| Diagramm | Fachliche Frage |
|---|---|
| Scatterplot | Steigt der Diamantenpreis mit dem Gewicht? |
| Histogramm | Welche Gewichte kommen besonders häufig vor? |
| Dichte-Heatmap | Wo konzentrieren sich Beobachtungen? |
| Boxplot | Wie unterscheiden sich Preisverteilungen nach Schliffqualität? |
| Korrelations-Heatmap | Welche numerischen Merkmale hängen linear zusammen? |

Ein Boxplot zeigt Median, Quartile und mögliche Ausreißer. Eine Korrelation zwischen -1 und +1 beschreibt einen linearen Zusammenhang, aber keine Ursache.

## Programmierung mit PySpark

```python
people = spark.createDataFrame([("Ada", 32), ("Ben", 17)], ["name", "age"])
people.show()
people.printSchema()
print(people.count())
```

In Databricks kann auch `display(people.head(10))` verwendet werden. head(10) liefert eine Liste von maximal zehn Row-Objekten; limit(10) dagegen einen DataFrame.

```python
pdf = people.toPandas()
pdf["age"].hist(bins=10)
```

Für Diagramme mit Matplotlib wird anschließend plt.show() aufgerufen.

## Hinweise für die Praxis

toPandas() überträgt sämtliche ausgewählten Daten zum Driver. Bei großen Beständen zuerst filtern, aggregieren oder eine Stichprobe bilden. Python-Diagramme sind als Code versionierbar und automatisierbar; SQL eignet sich besonders zur vorgelagerten verteilten Aggregation.

| Ausführungsvariante | Python läuft | Spark läuft |
|---|---|---|
| Lokales Python-Programm | Dev Container | Lokal |
| Connect-Python-Programm | Dev Container | Databricks |
| Connect-Notebook | Lokaler Kernel | Databricks |
| Natives Databricks-Notebook | Databricks | Databricks |

## Beispiele und Notebooks

- [first_dataframe.py](src/python/first_dataframe.py): Erzeugt einen DataFrame aus Python-Tupeln, zeigt Spark-Version und Master sowie Daten, Spalten und Anzahl der Zeilen.

- [first_dataframe.py (Databricks Connect)](src/databricks-connect/first_dataframe.py): Dieselbe Anwendung mit lokalem Python-Prozess und entfernter Spark-Ausführung auf Databricks.

- [first_dataframe.ipynb (Jupyter Notebook mit Databricks Connect)](src/databricks-connect/first_dataframe.ipynb): Dieselbe Connect-Anwendung in einzelnen lokal ausgeführten Notebook-Zellen.

- [first_dataframe.ipynb (Jupyter Notebook)](src/notebook/first_dataframe.ipynb): Dieselben Beispieldaten und DataFrame-Operationen in einzelnen Notebook-Zellen, ergänzt um display() und printSchema().

Beide Python-Programme sind eigenständige Anwendungen mit main(). Das lokale Beispiel erzeugt eine SparkSession, das Connect-Beispiel eine DatabricksSession. Das Databricks Notebook nutzt die bereitgestellte SparkSession.

Alle vier Beispiele registrieren den DataFrame als temporäre View `people` und selektieren volljährige Personen mit derselben SQL-Abfrage. Die Python-Programme und das Connect-Notebook verwenden `spark.sql(...).show()`, das Databricks Notebook eine eigene `%sql`-Zelle. Die View gilt innerhalb der jeweiligen SparkSession.

- [diamonds_visualization.ipynb](src/notebook/diamonds_visualization.ipynb): CSV direkt aus dem Databricks Git Folder mit Pandas lesen, einen Spark DataFrame erzeugen und Streudiagramm, Histogramm, Dichte-Heatmap, Boxplot und Korrelations-Heatmap mit Pandas und Matplotlib darstellen. Kein Volume erforderlich.

- [diamonds_visualization_python_vs_sql.ipynb](src/notebook/diamonds_visualization_python_vs_sql.ipynb): Vergleich von Python-Histogramm und SQL-Aggregation als Motivation „Warum Python?“; codebasierte Visualisierung statt manueller Diagrammkonfiguration.

## Ausführung

Allgemeine Hinweise: [Trainingsmaterialien](../README.md).

Im Dev Container vom Repository-Wurzelverzeichnis aus:

```bash
python training/pyspark/step-by-step/09-spark-grundlagen/src/python/first_dataframe.py
```

### Databricks Connect

In VS Code den Interpreter `/opt/venvs/databricks-connect/bin/python` auswählen oder das Programm explizit starten:

```bash
/opt/venvs/databricks-connect/bin/python training/pyspark/step-by-step/09-spark-grundlagen/src/databricks-connect/first_dataframe.py
```

Voraussetzung ist eine gültige Databricks-Authentifizierung und ein kompatibles Compute. Für Serverless Compute kann bei entsprechender Unterstützung `DATABRICKS_SERVERLESS_COMPUTE_ID=auto` gesetzt werden. Siehe Dev-Container-Konfiguration.

Das Python-Programm läuft lokal, die Spark-Operationen werden auf Databricks ausgeführt. Anders als beim lokalen Beispiel steht `spark.sparkContext.master` nicht zur Verfügung. `spark.stop()` beendet die Client-Session, nicht das entfernte Compute. Keine Zugangsdaten im Programm hinterlegen.

### Jupyter Notebook mit Databricks Connect

`src/databricks-connect/first_dataframe.ipynb` in VS Code öffnen und über **Select Kernel** den Interpreter `/opt/venvs/databricks-connect/bin/python` auswählen. Die Zellen der Reihe nach ausführen. Die Authentifizierung erfolgt wie beim Connect-Python-Programm; alternativ enthält das Notebook eine auskommentierte Variante mit Host und interaktiver Token-Eingabe. Der Python-Kernel läuft lokal, Spark auf Databricks. `ipykernel` ist im Dev Container vorgesehen.

### Databricks Notebook

Die Notebooks unter `src/notebook/` sind für Databricks vorgesehen. Die Datei `src/notebook/first_dataframe.ipynb` ist ein Jupyter Notebook im ipynb-Format. Es lässt sich mit der Jupyter Extension in VS Code als Notebook öffnen. Die Ausführung ist für Databricks vorgesehen: spark, display() und %sql werden dort bereitgestellt und sind lokal nicht ohne zusätzliche Anpassungen verfügbar. In den Databricks Workspace importieren oder über einen Git Folder öffnen, mit verfügbarem Compute verbinden und alle Zellen ausführen. Keine zusätzliche PySpark-Installation erforderlich. Die Spark-Version richtet sich nach der Databricks-Umgebung.

## Weiterführende Dokumentation

[DataFrame Quickstart](https://spark.apache.org/docs/4.0.1/api/python/getting_started/quickstart_df.html); [Kapitel 1 – Create a DataFrame und View the DataFrame](https://spark.apache.org/docs/4.0.1/api/python/user_guide/dataframes.html). Eigene Ergänzung: [Spark-Architektur](spark-architektur.md).
