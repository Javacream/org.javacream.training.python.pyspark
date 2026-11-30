# Dateiverarbeitung in Databricks

Die lokalen Beispiele in UE 10, 15 und 16 verwenden TemporaryDirectory und löschen ihre Dateien automatisch. UE 09, 11, 12, 14 haben keine expliziten Dateizugriffe; UE 13 enthält optionalen JDBC-Lesezugriff.

## Unity Catalog Volume vorbereiten

Im Catalog Explorer einen beschreibbaren Katalog und ein Schema auswählen. Dort ein Managed Volume namens pyspark_training anlegen. Alternativ mit SQL (Platzhalter ersetzen):

```sql
CREATE VOLUME IF NOT EXISTS `<catalog>`.`<schema>`.pyspark_training;
```

Erforderlich sind die entsprechenden Unity-Catalog-Berechtigungen (USE CATALOG, USE SCHEMA, CREATE VOLUME für die Erstellung; READ VOLUME und WRITE VOLUME für die Nutzung). Ein bereits vorhandenes beschreibbares Volume kann ebenfalls verwendet werden.

In den Notebooks 10, 15 und 16 volume_root auf /Volumes/<catalog>/<schema>/pyspark_training setzen. Für parallele Teilnehmer getrennte Volumes oder eigene Unterverzeichnisse verwenden, da die Beispiele ihre Dateien überschreiben.

## Dateien

- 10: people.csv, people.json
- 15: ranked.parquet/ (Spark-Ausgabeverzeichnis)
- 16: people.json, orders.csv, output.parquet/ (Spark-Ausgabeverzeichnis)

Python Path.write_text und Spark read/write verwenden denselben Volume-Pfad. Dateien bleiben nach dem Lauf erhalten und sind im Catalog Explorer sichtbar. Sie gehören nicht zum Git Folder. Keine DBFS-Root- oder lokalen /tmp-Pfade für gemeinsame Spark-Dateien verwenden. Parquet-Ausgaben bestehen aus Part-Dateien und ggf. Metadaten.

Die Notebooks verwenden die bereitgestellte SparkSession und wurden nicht auf einem realen Serverless Workspace ausgeführt.
