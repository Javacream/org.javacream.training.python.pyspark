# PySpark – Trainingsmaterialien

Die Blöcke richten sich an beginnende Datenanalysten. Lies zunächst die Motivation und Grundlagen, führe dann die Beispiele aus und überprüfe die Ergebnisse. Die Blocknummern sind keine Unterrichtseinheiten.

## Lernpfad

- [Block 09 – Spark-Grundlagen](09-spark-grundlagen/README.md)
- [Block 10 – Daten einlesen und untersuchen](10-daten-einlesen-und-untersuchen/README.md)
- [Block 11 – DataFrame-Transformationen](11-dataframe-transformationen/README.md)
- [Block 12 – Aggregationen](12-aggregationen/README.md)
- [Block 13 – Daten kombinieren](13-daten-kombinieren/README.md)
- [Block 14 – Spark-Ausführungsmodell](14-spark-ausfuehrungsmodell/README.md)
- [Block 15 – Weitere Verarbeitungskonzepte](15-weitere-verarbeitungskonzepte/README.md)
- [Block 16 – Machine Learning](16-machine-learning/README.md)
- [Block 17 – Abschlussübung](17-abschlussuebung/README.md)

## Ausführung

Lokal: Dev Container mit der vorhandenen Konfiguration öffnen und die angegebenen Befehle vom Repository-Wurzelverzeichnis aus starten. Spark ist bereits vorgesehen; Installationszellen externer Tutorials überspringen. Die Apache-Spark-Dokumentation in den Blöcken bezieht sich auf Version 4.0.1.

Databricks: Git Folder öffnen, Notebook unter src/notebook auswählen, verfügbares Compute verbinden und Zellen von oben nach unten ausführen. SparkSession spark und display() werden bereitgestellt. Bei Databricks Connect läuft Python lokal, Spark entfernt; siehe Block 09. Die tatsächliche Spark-Version hängt vom Compute ab. Nicht alle lokalen APIs werden von Serverless unterstützt.

[Dateiverarbeitung in Databricks](databricks-dateiverarbeitung.md) erläutert Volumes. Die [Diamonds-CSV](diamonds.csv) wird in den entsprechenden Notebooks direkt aus dem Git Folder mit Pandas gelesen.

Kurze Codeausschnitte in den Handouts erläutern Konzepte und setzen gegebenenfalls bereits vorhandene DataFrames, Imports oder Pfade voraus. Die verlinkten Programme und Notebooks sind die vollständigen Beispiele.
