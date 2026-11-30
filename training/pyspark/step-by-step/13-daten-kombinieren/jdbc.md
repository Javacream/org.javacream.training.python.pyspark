# Datenbankzugriff mit Spark JDBC

## Verbindung zum Python-Teil

| Python sqlite3 | PySpark JDBC |
|---|---|
| Python-Datenbanktreiber | Java-JDBC-Treiber (JAR) |
| Connection und Cursor | Spark DataFrameReader/DataFrameWriter |
| execute und fetch | Datenquelle konfigurieren, DataFrame verarbeiten |
| Ergebnis im Python-Prozess | Verarbeitung in Spark-Partitionen |

SparkSession ist keine Datenbankverbindung. Spark verwaltet JDBC-Verbindungen für die Verarbeitung; Python-Cursor werden nicht verwendet. SQLite ist dateibasiert und für die Demonstration eines verteilten JDBC-Zugriffs ungeeignet. PostgreSQL ist eine mögliche serverbasierte Alternative.

## Voraussetzungen

Eine erreichbare Datenbank, eine JDBC-URL, ein passender JDBC-Treiber für die JVM und gegebenenfalls Zugangsdaten. Der Treiber muss für Driver und Executors verfügbar sein, z. B. mit spark-submit --jars /pfad/zum/treiber.jar. Der Standard-Dev-Container enthält keine externe Datenbank oder zusätzlichen JDBC-Treiber.

## Lesen

```python
import os
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("JDBC").getOrCreate()
try:
    people = (spark.read.format("jdbc")
              .option("url", os.environ["TRAINING_JDBC_URL"])
              .option("dbtable", "people")
              .option("driver", "org.postgresql.Driver")
              .option("user", os.environ["TRAINING_DB_USER"])
              .option("password", os.environ["TRAINING_DB_PASSWORD"])
              .load())
    people.select("name").show(10)
finally:
    spark.stop()
```

Beispiel-URL: jdbc:postgresql://database:5432/training. Host und Datenbankname sind an die tatsächlich erreichbare Umgebung anzupassen. Zugangsdaten nicht im Repository speichern. Die JDBC-Option query ermöglicht alternativ eine SQL-Abfrage; query und dbtable dürfen nicht gemeinsam gesetzt werden.

## Paralleler Zugriff

Mit partitionColumn, lowerBound, upperBound und numPartitions kann Spark einen JDBC-Lesezugriff auf mehrere Partitionen aufteilen. Die Partitionsspalte muss numerisch, Datum oder Timestamp sein. Die Grenzen bestimmen die Aufteilung, nicht einen Filter auf die Ergebnisdaten. numPartitions begrenzt auch die Zahl gleichzeitiger JDBC-Verbindungen; zu viele Verbindungen können die Datenbank überlasten. Spark kann geeignete Filter und Projektionen an die Datenbank delegieren (Pushdown).

## Schreiben

DataFrames lassen sich über df.write.format("jdbc") mit vergleichbaren Verbindungsoptionen speichern. append ergänzt Daten, overwrite kann vorhandene Tabellen beziehungsweise Inhalte ersetzen: nur mit einer geeigneten Testtabelle demonstrieren. Transaktionen über mehrere Partitionen sind nicht automatisch eine einzige globale Transaktion.

## Trainingsbeispiel

[jdbc_optional.py](src/python/jdbc_optional.py) erläutert die notwendigen Optionen und liest bei vorhandener Umgebung eine Tabelle. Das bestehende Beispiel setzt keine separaten Benutzer/Passwort-Optionen; für authentifizierte Datenbanken dient das obige Snippet als Ergänzung. JDBC bleibt optional, Joins und Spark SQL laufen auch ohne Datenbank.

## Weiterführende Dokumentation

- [JDBC To Other Databases](https://spark.apache.org/docs/4.0.1/sql-data-sources-jdbc.html)
