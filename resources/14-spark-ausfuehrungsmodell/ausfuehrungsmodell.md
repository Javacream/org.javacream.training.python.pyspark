# Spark – Ausführungsmodell

## Transformationen und Actions

Transformationen wie filter, select und withColumn erzeugen neue DataFrames und beschreiben eine Berechnung. Spark führt diese in der Regel erst bei einer Action aus (Lazy Evaluation). Actions sind beispielsweise show, count, collect und das Schreiben von Daten über write. Schema-Inferenz oder bestimmte Metadatenoperationen können bereits vorher Arbeit auslösen.

```python
numbers = spark.range(100)
even = numbers.filter(numbers.id % 2 == 0)
even.explain(mode="formatted")
print(even.count())
```

Der Filter definiert einen Plan; count benötigt ein Ergebnis. Ohne Cache kann eine weitere Action Teile der Berechnung erneut ausführen. collect überträgt sämtliche Ergebniszeilen zum Driver und ist nur für kleine Ergebnisse geeignet.

## Pläne und DAG

Spark SQL analysiert den logischen Plan, optimiert ihn (Catalyst) und wählt einen physischen Ausführungsplan. explain zeigt diese Pläne, nicht tatsächlich gemessene Laufzeiten. Ein DAG (Directed Acyclic Graph) beschreibt Abhängigkeiten zwischen Berechnungsschritten. Der SQL-Plan und der Stage-DAG sind verwandte, aber unterschiedliche Darstellungen.

| Begriff | Bedeutung |
|---|---|
| Job | Ausführung einer Berechnung; eine Action kann mehrere Jobs auslösen |
| Stage | Gruppe von Tasks, die ohne weitere Shuffle-Grenze verarbeitet werden kann |
| Task | Arbeitseinheit für eine Partition innerhalb einer Stage |
| Partition | Logischer Teil eines verteilten Datensatzes |
| Shuffle | Umverteilung von Daten zwischen Partitionen, etwa bei Gruppierung |

```mermaid
flowchart LR
    A[Partition 1] --> C[Filter]
    B[Partition 2] --> D[Filter]
    C --> S[Shuffle nach Schlüssel]
    D --> S
    S --> E[Aggregation Partition A]
    S --> F[Aggregation Partition B]
```

Die Skizze ist vereinfacht: Spark kann lokale Voraggregationen nutzen, Joins per Broadcast ausführen und mit Adaptive Query Execution den Plan zur Laufzeit anpassen.

## Partitionierung und Performance

Partitionen ermöglichen parallele Tasks; ihre Anzahl ist nicht gleich der Anzahl der Worker. repartition kann einen Shuffle verursachen, coalesce reduziert oft ohne vollständigen Shuffle. Zu wenige Partitionen begrenzen Parallelität, zu viele verursachen Overhead. Ungleich verteilte Schlüssel können einzelne Tasks überlasten (Skew). Caching ist sinnvoll bei wiederholt genutzten Zwischenergebnissen; cache allein materialisiert normalerweise noch nichts. unpersist gibt den Cache frei.

## Demonstration

Das Beispiel [execution_plan.py](src/python/execution_plan.py) zeigt Partitionen, einen formatierten Plan und eine Action. Für eine interaktive UI-Demonstration kann der Trainer vor spark.stop() vorübergehend input() einfügen. Port 4040 muss erreichbar sein. In der UI Jobs, Stages und SQL-Plan vergleichen. Die UI ist kein Beleg für einen Mehrknotencluster: auch lokale Anwendungen haben eine Application UI.

## Weiterführende Dokumentation

- [RDD Programming Guide – Transformations und Actions](https://spark.apache.org/docs/4.0.1/rdd-programming-guide.html)
- [SQL Performance Tuning](https://spark.apache.org/docs/4.0.1/sql-performance-tuning.html)
- [PySpark User Guide – Spark UI](https://spark.apache.org/docs/4.0.1/api/python/user_guide/bugbusting.html)
