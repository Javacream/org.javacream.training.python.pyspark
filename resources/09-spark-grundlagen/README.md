# UE 9 – Spark-Grundlagen

## Lernziele

Spark-Architektur sowie lokale und entfernte Ausführung erklären; eine SparkSession erzeugen und erste Ergebnisse abrufen.

## Relevante Begriffe und Konzepte

SparkSession, Driver, Executor, Cluster Manager, DataFrame, Action.

## Weiterführende Dokumentation

[DataFrame Quickstart](https://spark.apache.org/docs/4.0.1/api/python/getting_started/quickstart_df.html); [Kapitel 1 – Create a DataFrame und View the DataFrame](https://spark.apache.org/docs/4.0.1/api/python/user_guide/dataframes.html). Eigene Ergänzung: [Spark-Architektur](spark-architektur.md).

Alle Apache-Spark-Links beziehen sich auf Version 4.0.1. Die Installation ist im Dev Container bereits vorgesehen; Notebook-Installationszellen nicht ausführen.

## Beispiele

- [first_dataframe.py](src/python/first_dataframe.py): Erzeugt einen DataFrame aus Python-Tupeln, zeigt Spark-Version und Master sowie Daten, Spalten und Anzahl der Zeilen.

- [first_dataframe.py (Databricks Connect)](src/databricks-connect/first_dataframe.py): Dieselbe Anwendung mit lokalem Python-Prozess und entfernter Spark-Ausführung auf Databricks.

- [first_dataframe.ipynb (Jupyter Notebook mit Databricks Connect)](src/databricks-connect/first_dataframe.ipynb): Dieselbe Connect-Anwendung in einzelnen lokal ausgeführten Notebook-Zellen.

- [first_dataframe.ipynb (Jupyter Notebook)](src/notebook/first_dataframe.ipynb): Dieselben Beispieldaten und DataFrame-Operationen in einzelnen Notebook-Zellen, ergänzt um display() und printSchema().

Beide Python-Programme sind eigenständige Anwendungen mit main(). Das lokale Beispiel erzeugt eine SparkSession, das Connect-Beispiel eine DatabricksSession. Das Databricks Notebook nutzt die bereitgestellte SparkSession.

Alle vier Beispiele registrieren den DataFrame als temporäre View `people` und selektieren volljährige Personen mit derselben SQL-Abfrage. Die Python-Programme und das Connect-Notebook verwenden `spark.sql(...).show()`, das Databricks Notebook eine eigene `%sql`-Zelle. Die View gilt innerhalb der jeweiligen SparkSession.

## Ausführung

Im Dev Container vom Repository-Wurzelverzeichnis aus:

```bash
python resources/09-spark-grundlagen/src/python/first_dataframe.py
```

### Databricks Connect

In VS Code den Interpreter `/opt/venvs/databricks-connect/bin/python` auswählen oder das Programm explizit starten:

```bash
/opt/venvs/databricks-connect/bin/python resources/09-spark-grundlagen/src/databricks-connect/first_dataframe.py
```

Voraussetzung ist eine gültige Databricks-Authentifizierung und ein kompatibles Compute. Für Serverless Compute kann bei entsprechender Unterstützung `DATABRICKS_SERVERLESS_COMPUTE_ID=auto` gesetzt werden. Siehe [Entwicklungsumgebung](../../pyspark-environment/README.md).

Das Python-Programm läuft lokal, die Spark-Operationen werden auf Databricks ausgeführt. Anders als beim lokalen Beispiel steht `spark.sparkContext.master` nicht zur Verfügung. `spark.stop()` beendet die Client-Session, nicht das entfernte Compute. Keine Zugangsdaten im Programm hinterlegen.

### Jupyter Notebook mit Databricks Connect

`src/databricks-connect/first_dataframe.ipynb` in VS Code öffnen und über **Select Kernel** den Interpreter `/opt/venvs/databricks-connect/bin/python` auswählen. Die Zellen der Reihe nach ausführen. Die Authentifizierung erfolgt wie beim Connect-Python-Programm; alternativ enthält das Notebook eine auskommentierte Variante mit Host und interaktiver Token-Eingabe. Der Python-Kernel läuft lokal, Spark auf Databricks. `ipykernel` ist im Dev Container vorgesehen.

### Databricks Notebook

Die Datei `src/notebook/first_dataframe.ipynb` ist ein Jupyter Notebook im ipynb-Format. Es lässt sich mit der Jupyter Extension in VS Code als Notebook öffnen. Die Ausführung ist für Databricks vorgesehen: spark, display() und %sql werden dort bereitgestellt und sind lokal nicht ohne zusätzliche Anpassungen verfügbar. In den Databricks Workspace importieren oder über einen Git Folder öffnen, mit verfügbarem Compute verbinden und alle Zellen ausführen. Keine zusätzliche PySpark-Installation erforderlich. Die Spark-Version richtet sich nach der Databricks-Umgebung.
