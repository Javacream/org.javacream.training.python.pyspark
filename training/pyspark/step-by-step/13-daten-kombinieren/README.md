# Block 13 – Daten kombinieren

## Motivation

Bestellungen enthalten häufig nur eine Kundennummer. Für eine Analyse nach Kundenname oder Region müssen Bestellungen mit Kundendaten verbunden werden.

## Lernziele

DataFrames verbinden, SQL und DataFrame API kombinieren und relationale Datenquellen einordnen.

## Grundlagen und relevante Begriffe

Ein Join verbindet Zeilen anhand eines gemeinsamen Schlüssels.

| Join-Typ | Ergebnis |
|---|---|
| Inner | Nur passende Zeilen beider Seiten |
| Left | Alle linken Zeilen, fehlende rechte Werte als NULL |
| Right | Alle rechten Zeilen, fehlende linke Werte als NULL |
| Full outer | Alle Zeilen beider Seiten |

Beispiel: Kunden 1 und 2, Bestellungen nur für Kunde 1. Ein Inner Join enthält nur Kunde 1; ein Left Join mit Kunden links enthält auch Kunde 2. Hat Kunde 1 zwei Bestellungen, entstehen zwei Ergebniszeilen.

Eine temporäre View gibt einem DataFrame einen SQL-Namen innerhalb der SparkSession. JDBC ermöglicht Zugriff auf relationale Datenbanken über einen Treiber; siehe [JDBC-Datenbankzugriff](jdbc.md).

## Programmierung mit PySpark

```python
combined = people.join(orders, "person_id", "left")
combined.createOrReplaceTempView("combined")
spark.sql("""
    SELECT person_id, SUM(amount) AS total
    FROM combined
    GROUP BY person_id
""").show()
```

Dieselbe Aggregation ist mit groupBy und agg möglich. SQL und DataFrame API verwenden denselben Spark-Ausführungsmechanismus.

## Hinweise für die Praxis

Prüfe vor einem Join die Eindeutigkeit der Schlüssel, Datentypen und fehlende Werte. Mehrfach vorkommende Schlüssel auf beiden Seiten können die Zeilenzahl vervielfachen und Kennzahlen verfälschen. Ein NULL-Schlüssel passt bei gewöhnlicher Gleichheit nicht zu einem anderen NULL-Schlüssel. JDBC bleibt eine optionale Vertiefung.

## Beispiele und Notebooks

- [joins_and_sql.py](src/python/joins_and_sql.py): Verbindet Personen und Bestellungen über einen Left Join, registriert eine temporäre View und aggregiert Beträge mit SQL.
- [jdbc_optional.py](src/python/jdbc_optional.py): Optionale JDBC-Lesedemonstration. Benötigt eine erreichbare Datenbank, den passenden JDBC-Treiber auf dem Spark-Classpath und die Variablen TRAINING_JDBC_URL, TRAINING_JDBC_TABLE und TRAINING_JDBC_DRIVER. Ohne diese Variablen beendet sich das Beispiel mit einem Hinweis.

## Ausführung

Allgemeine Hinweise: [Trainingsmaterialien](../README.md).

Im Dev Container vom Repository-Wurzelverzeichnis aus:

```bash
python training/pyspark/step-by-step/13-daten-kombinieren/src/python/joins_and_sql.py
python training/pyspark/step-by-step/13-daten-kombinieren/src/python/jdbc_optional.py
```

### Databricks Notebook

[joins_and_sql.ipynb](src/notebook/joins_and_sql.ipynb) über einen Git Folder in Databricks öffnen, Serverless Compute auswählen und die Zellen ausführen. Die SparkSession wird bereitgestellt.

JDBC bleibt eine optionale lokale Demonstration; kein JDBC-Notebook für Serverless ohne geprüfte Datenbankverbindung und Treiberunterstützung.

## Weiterführende Dokumentation

[Kapitel 3 – When DataFrames Collide](https://spark.apache.org/docs/4.0.1/api/python/user_guide/dataprep.html), [Kapitel 6 – Running SQL with PySpark und Using SQL and DataFrame API Interchangeably](https://spark.apache.org/docs/4.0.1/api/python/user_guide/sql.html). Eigene Ergänzung: [JDBC-Datenbankzugriff](jdbc.md).
