# PySpark DataFrame – Vertiefung

Eigenständige Databricks-Notebooks für beginnende Datenanalysten. Die Gruppierung orientiert sich am fachlichen Analyseprozess und umfasst auch verwandte APIs wie Column, GroupedData, Reader und Writer.

## Notebooks

- [DataFrames erzeugen und einlesen](01-creating-and-reading.ipynb)
- [DataFrames untersuchen](02-inspection-and-exploration.ipynb)
- [Auswahl und Filterung](03-selection-and-filtering.ipynb)
- [Spaltentransformationen](04-column-transformations.ipynb)
- [Datenbereinigung und Datenqualität](05-data-cleaning.ipynb)
- [Sortierung](06-sorting.ipynb)
- [Gruppierung und Aggregation](07-grouping-and-aggregation.ipynb)
- [DataFrames kombinieren](08-combining-dataframes.ipynb)
- [Window Functions](09-window-functions.ipynb)
- [Statistische Datenanalyse](10-statistical-analysis.ipynb)
- [Komplexe Datenstrukturen](11-complex-data-types.ipynb)
- [Diagrammerstellung und Visualisierung](12-data-visualization.ipynb)
- [Integration von Spark SQL](13-sql-integration.ipynb)
- [DataFrames schreiben und speichern](14-writing-and-persisting.ipynb)
- [Konvertierung und Zugriff aus Python](15-data-conversion.ipynb)
- [Ausführungsmodell und Performance](16-execution-and-optimization.ipynb)

## Ausführung und Dateien

Notebooks im Databricks Git Folder öffnen, Compute verbinden und Zellen von oben nach unten ausführen. Die Beispiele verwenden die bereitgestellte SparkSession. Alle Dateien liegen im Notebook-Verzeichnis; keine Volumes. Python/Pandas übernimmt lokale Workspace-Dateizugriffe, weil native Spark-Dateioperationen auf Serverless dort eingeschränkt sind. Schreibbeispiele benötigen Schreibrechte und erzeugen demo_*-Dateien, die lokal per .gitignore ausgeschlossen sind. Parquet benötigt pyarrow. Optionale APIs für klassisches Compute sind ausdrücklich gekennzeichnet. Die Notebooks wurden noch nicht auf Databricks ausgeführt.
