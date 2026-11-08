# UE 13 – Daten kombinieren

## Lernziele

DataFrames verbinden, SQL und DataFrame API kombinieren und relationale Datenquellen einordnen.

## Relevante Begriffe und Konzepte

Join, Join-Schlüssel, Left Join, temporäre View, Spark SQL, JDBC.

## Weiterführende Dokumentation

[Kapitel 3 – When DataFrames Collide](https://spark.apache.org/docs/4.0.1/api/python/user_guide/dataprep.html), [Kapitel 6 – Running SQL with PySpark und Using SQL and DataFrame API Interchangeably](https://spark.apache.org/docs/4.0.1/api/python/user_guide/sql.html). Eigene Ergänzung: [JDBC-Datenbankzugriff](jdbc.md).

Alle Apache-Spark-Links beziehen sich auf Version 4.0.1. Die Installation ist im Dev Container bereits vorgesehen; Notebook-Installationszellen nicht ausführen.

## Beispiele

- [joins_and_sql.py](src/python/joins_and_sql.py): Verbindet Personen und Bestellungen über einen Left Join, registriert eine temporäre View und aggregiert Beträge mit SQL.
- [jdbc_optional.py](src/python/jdbc_optional.py): Optionale JDBC-Lesedemonstration. Benötigt eine erreichbare Datenbank, den passenden JDBC-Treiber auf dem Spark-Classpath und die Variablen TRAINING_JDBC_URL, TRAINING_JDBC_TABLE und TRAINING_JDBC_DRIVER. Ohne diese Variablen beendet sich das Beispiel mit einem Hinweis.

Die Beispiele sind eigenständige Anwendungen mit main(), keine Unit Tests.

## Ausführung

Im Dev Container vom Repository-Wurzelverzeichnis aus:

```bash
python resources/13-daten-kombinieren/src/python/joins_and_sql.py
python resources/13-daten-kombinieren/src/python/jdbc_optional.py
```

### Databricks Notebook

[joins_and_sql.ipynb](src/notebook/joins_and_sql.ipynb) über einen Git Folder in Databricks öffnen, Serverless Compute auswählen und die Zellen ausführen. Die SparkSession wird bereitgestellt.

JDBC bleibt eine optionale lokale Demonstration; kein JDBC-Notebook für Serverless ohne geprüfte Datenbankverbindung und Treiberunterstützung.
