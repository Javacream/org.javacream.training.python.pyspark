# Block 17 – Abschlussübung

## Motivation

In realen Datenprojekten werden einzelne Verarbeitungsschritte zu einer wiederholbaren Pipeline verbunden. Die vorhandene Referenzanwendung kombiniert Personen und Bestellungen und ermittelt Bestellsummen. Die eigentliche Teilnehmeraufgabe wird separat bereitgestellt.

## Lernziele

Die bisher erlernten Schritte zu einer ETL-Pipeline verbinden.

## Grundlagen und relevante Begriffe

ETL steht für Extract (Daten lesen), Transform (bereinigen, verbinden und aggregieren) und Load (Ergebnisse speichern).

Die Referenz verwendet Personen mit person_id und name sowie Bestellungen mit person_id und amount. Fehlende Beträge werden ausgeschlossen; ein Left Join erhält auch Personen ohne gültige Bestellungen.

| Begriff | Bedeutung |
|---|---|
| Schema | Definierte Struktur der Eingangsdaten |
| Datenqualität | Vollständigkeit, Plausibilität und Konsistenz |
| Join | Verknüpfung über person_id |
| Aggregation | Bestellsummen je Person |
| Parquet | Typisiertes Ausgabeformat |

## Programmierung mit PySpark

Die Referenzanwendung und das Notebook zeigen die vollständige Pipeline. Als Orientierung für die Bearbeitung: Eingabedaten untersuchen, Schemas festlegen, fehlende Beträge behandeln, Bestellungen aggregieren, Personen verbinden und Ergebnis speichern. Die konkrete Aufgabenstellung und ihre Anforderungen werden vom Trainer separat vorgegeben.

## Hinweise für die Praxis

Zur Selbstkontrolle: Stimmen Zeilenzahlen und Schlüssel? Sind fehlende Beträge fachlich korrekt behandelt? Entsprechen Summen den gültigen Bestellungen? Bleiben Personen ohne Bestellungen erhalten? Lässt sich die Parquet-Ausgabe erneut lesen? Die Referenz ist eine Lösungshilfe und sollte erst nach einem eigenen Lösungsversuch betrachtet werden.

## Beispiele und Notebooks

- [etl_pipeline.py](src/python/etl_pipeline.py): Referenzanwendung: erzeugt CSV und JSON, liest mit expliziten Schemas, filtert fehlende Beträge, aggregiert Bestellungen, verbindet Personen und schreibt Parquet. Temporäre Dateien werden am Ende gelöscht.

## Ausführung

Allgemeine Hinweise: [Trainingsmaterialien](../README.md).

Im Dev Container vom Repository-Wurzelverzeichnis aus:

```bash
python training/pyspark/step-by-step/17-abschlussuebung/src/python/etl_pipeline.py
```

### Databricks Notebook

[etl_pipeline.ipynb](src/notebook/etl_pipeline.ipynb) über einen Git Folder in Databricks öffnen, Serverless Compute auswählen und die Zellen ausführen. Die SparkSession wird bereitgestellt.

Lokal werden Dateien in einem temporären Verzeichnis erzeugt und automatisch gelöscht. Im Notebook bleiben sie unter `/Volumes/<catalog>/<schema>/pyspark_training/17/` erhalten. Vorher ein beschreibbares Volume anlegen und den Pfad in der ersten Code-Zelle anpassen. Siehe [Dateiverarbeitung in Databricks](../databricks-dateiverarbeitung.md).

## Weiterführende Dokumentation

[Kapitel 3 – Datenverarbeitung](https://spark.apache.org/docs/4.0.1/api/python/user_guide/dataprep.html), [Kapitel 7 – Daten lesen und schreiben](https://spark.apache.org/docs/4.0.1/api/python/user_guide/loadandbehold.html). Die konkrete Teilnehmeraufgabe erstellt der Trainer separat.
