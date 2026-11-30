# Block 14 – Spark-Ausführungsmodell

## Motivation

Bei großen Datenbeständen ist entscheidend, wann Berechnungen stattfinden und wie viel Datenverkehr sie erzeugen. Spark plant Operationen zunächst, um sie gemeinsam optimieren zu können.

## Lernziele

Lazy Evaluation und Actions unterscheiden, Pläne interpretieren und Partitionierung erklären.

## Grundlagen und relevante Begriffe

Lazy Evaluation bedeutet, dass Transformationen zunächst einen Plan aufbauen. Erst eine Action fordert Ergebnisse an. Ein DAG ist ein gerichteter azyklischer Graph von Abhängigkeiten.

| Begriff | Bedeutung |
|---|---|
| Transformation | Beschreibt eine neue Berechnung |
| Action | Löst die für ein Ergebnis nötige Ausführung aus |
| Job | Ausführung im Zusammenhang mit einer Action |
| Stage | Gruppe von Tasks, häufig durch Shuffle-Grenzen getrennt |
| Task | Verarbeitung einer Partition innerhalb einer Stage |
| Shuffle | Umverteilung von Daten zwischen Partitionen |
| Partition | Teilmenge der Daten |

Bei groupBy müssen beispielsweise gleiche Schlüssel zusammengeführt werden. Das kann einen Shuffle erfordern. Mehr Details: [Ausführungsmodell](ausfuehrungsmodell.md).

## Programmierung mit PySpark

```python
filtered = sales.filter("amount > 100").select("category", "amount")
filtered.explain("formatted")
print(filtered.count())
```

explain() zeigt den Plan, count() fordert das Ergebnis an. Im Plan können beispielsweise Filter, Scan und Exchange (Datenaustausch) erscheinen. Die konkrete Darstellung hängt von Datenquelle und Optimierung ab.

## Hinweise für die Praxis

Wähle nur benötigte Spalten, filtere möglichst früh und vermeide unnötige Actions. collect() und toPandas() können den Driver überlasten. repartition() kann einen Shuffle verursachen; mehr Partitionen sind nicht automatisch schneller. Bei Serverless stehen nicht alle klassischen Spark-APIs zur Verfügung.

## Beispiele und Notebooks

- [execution_plan.py](src/python/execution_plan.py): Definiert Filter und berechnete Spalten, zeigt den formatierten Plan, löst eine count-Action aus und vergleicht Partitionszahlen.

## Ausführung

Allgemeine Hinweise: [Trainingsmaterialien](../README.md).

Im Dev Container vom Repository-Wurzelverzeichnis aus:

```bash
python training/pyspark/step-by-step/14-spark-ausfuehrungsmodell/src/python/execution_plan.py
```

### Databricks Notebook

[execution_plan.ipynb](src/notebook/execution_plan.ipynb) über einen Git Folder in Databricks öffnen, Serverless Compute auswählen und die Zellen ausführen. Die SparkSession wird bereitgestellt.

Das Notebook ersetzt RDD-Partitionsabfragen durch explain() für die Repartitionierung.

## Weiterführende Dokumentation

[Kapitel 4 – Spark UI](https://spark.apache.org/docs/4.0.1/api/python/user_guide/bugbusting.html), [Spark Configuration und Überblick](https://spark.apache.org/docs/4.0.1/cluster-overview.html). Eigene Ergänzung: [Ausführungsmodell](ausfuehrungsmodell.md).
