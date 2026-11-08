# Databricks – Begriffe, Architektur und Arbeitsweise

Databricks ist eine integrierte Datenplattform für Data Engineering, Data Warehousing, Data Science und KI. Apache Spark, Delta Lake, Unity Catalog und Photon bilden wesentliche technische Grundlagen.

## 1. Grundlegende Begriffe

| Begriff | Bedeutung |
|---|---|
| Data Lake | Speicherung strukturierter und unstrukturierter Daten |
| Data Warehouse | Strukturierte Datenhaltung für analytische Abfragen |
| Lakehouse | Verbindung von Data Lake und Data Warehouse |
| Data Engineering | Aufbereitung und Bereitstellung von Daten |
| Data Pipeline | Abfolge von Datenverarbeitungsschritten |
| ETL | Extract, Transform, Load |
| ELT | Extract, Load, Transform |
| Batch Processing | Verarbeitung abgegrenzter Datenmengen |
| Stream Processing | Kontinuierliche Verarbeitung eintreffender Daten |
| Data Governance | Verwaltung, Sicherheit und Kontrolle von Daten |
| Data Lineage | Nachvollziehbarkeit der Herkunft und Verarbeitung von Daten |

## 2. Gesamtarchitektur

```mermaid
flowchart TD
    A[Notebooks / SQL Editor / IDE / API] --> C[Spark Compute]
    A --> D[SQL Warehouse]
    J[Lakeflow Jobs und Pipelines] --> C
    J --> D
    C --> E[Delta Lake]
    D --> E
    E --> F[Cloud Object Storage]
    U[Unity Catalog] -. Governance .-> C
    U -. Governance .-> D
    U -. Metadaten .-> E
```

Storage und Compute sind getrennt. Persistente Daten bleiben beim Beenden der Rechenressourcen erhalten. Cloud Storage kann beispielsweise AWS S3, Azure ADLS oder Google Cloud Storage sein. Photon beschleunigt unterstützte SQL- und DataFrame-Operationen.

## 3. Infrastruktur

| Begriff | Bedeutung |
|---|---|
| Account | Übergeordnete Verwaltungseinheit |
| Workspace | Arbeitsumgebung für Entwickler und Analysten |
| Compute | Ressourcen zur Programmausführung |
| Cluster | Verbund von Rechnern zur verteilten Verarbeitung |
| Driver | Koordination der Spark-Anwendung |
| Worker | Rechner für verteilte Berechnungen |
| Executor | Prozess zur Ausführung von Spark Tasks |
| Databricks Runtime | Laufzeitumgebung mit Spark und weiteren Komponenten |
| Serverless Compute | Automatisch bereitgestellte und verwaltete Rechenressourcen |
| SQL Warehouse | Compute für SQL-Workloads |
| Control Plane | Verwaltung und Steuerung der Plattform |
| Compute Plane | Ausführung der Datenverarbeitung |

```mermaid
flowchart TD
    A[Control Plane: Web UI, REST API, Scheduling] --> B[Compute Plane]
    B --> C[Driver und Worker]
    C --> D[Persistenter Cloud Storage]
```

Classic Compute läuft typischerweise in der Cloud-Umgebung des Kunden. Bei Serverless Compute übernimmt Databricks die Bereitstellung und den Betrieb weitgehend selbst.

## 4. Apache Spark

| Begriff | Bedeutung |
|---|---|
| SparkSession | Zentraler Einstiegspunkt in die Spark API |
| DataFrame | Verteilte tabellarische Datenstruktur |
| RDD | Resilient Distributed Dataset |
| Partition | Teilmenge eines verteilten Datenbestands |
| Transformation | Definition einer Verarbeitungsoperation |
| Action | Auslösen einer Berechnung |
| Lazy Evaluation | Verzögerte Ausführung |
| DAG | Directed Acyclic Graph der Verarbeitungsschritte |
| Catalyst | Optimierung von Abfrageplänen |
| Shuffle | Umverteilung von Daten zwischen Partitionen |
| UDF | User Defined Function |
| Structured Streaming | Verarbeitung kontinuierlicher Datenströme |

```mermaid
flowchart TD
    A[SQL / PySpark] --> B[Driver: Ausführungsplanung]
    B --> C[Worker 1: Executor / Tasks]
    B --> D[Worker 2: Executor / Tasks]
    B --> E[Worker 3: Executor / Tasks]
    C --> F[Verteilte Daten / Delta Lake]
    D --> F
    E --> F
```

Photon ist eine native, vektorisierte Ausführungsengine. Nicht alle Spark-Operationen werden durch Photon ausgeführt. RDD-APIs stehen nicht in allen Compute-Varianten zur Verfügung.

## 5. Delta Lake

Delta Lake ist ein offenes Tabellenformat auf Basis dateibasierter Speicherung. Parquet-Dateien enthalten die Daten; das Transaction Log verwaltet den konsistenten Tabellenzustand.

```text
kunden/
├── _delta_log/
│   ├── 00000000000000000000.json
│   └── 00000000000000000001.json
├── part-00000.parquet
└── part-00001.parquet
```

| Begriff | Bedeutung |
|---|---|
| Parquet | Spaltenorientiertes Dateiformat |
| Delta Table | Tabelle mit Daten und Transaction Log |
| Transaction Log | Protokoll der Tabellenänderungen |
| ACID | Atomicity, Consistency, Isolation, Durability |
| Schema Enforcement | Überprüfung des Tabellenschemas |
| Schema Evolution | Kontrollierte Schemaänderung |
| Time Travel | Zugriff auf verfügbare frühere Tabellenzustände |
| MERGE | Insert, Update und gegebenenfalls Delete |
| OPTIMIZE | Optimierung der physischen Dateistruktur |
| VACUUM | Entfernen nicht mehr benötigter Datendateien |
| Liquid Clustering | Flexible Organisation der Daten zur Abfrageoptimierung |

```sql
CREATE TABLE kunden (
    id BIGINT,
    name STRING,
    stadt STRING
)
USING DELTA;
```

## 6. Unity Catalog

Unity Catalog verwaltet Metadaten, Berechtigungen und Datenabhängigkeiten. Der dreistufige Namensraum lautet Catalog.Schema.Table.

```mermaid
flowchart TD
    M[Metastore] --> C[Catalog: unternehmen]
    C --> S[Schema: vertrieb]
    C --> P[Schema: personal]
    S --> K[Table: kunden]
    P --> A[Table: mitarbeiter]
```

| Begriff | Bedeutung |
|---|---|
| Metastore | Übergeordnete Metadatenverwaltung |
| Catalog | Oberste Ebene des Namensraums |
| Schema | Gruppierung von Datenobjekten |
| Table | Persistente Tabelle |
| View | Logische Sicht auf Daten |
| Volume | Verwalteter Zugriff auf nichttabellarische Dateien |
| Managed Table | Plattformverwalteter Storage-Lebenszyklus |
| External Table | Extern verwalteter Speicherort |
| External Location | Verwaltete Referenz auf externen Cloud Storage |
| Privilege | Zugriffsberechtigung |
| Data Lineage | Nachvollziehbarkeit von Datenabhängigkeiten |

```sql
SELECT * FROM unternehmen.vertrieb.kunden;

GRANT SELECT
ON TABLE unternehmen.vertrieb.kunden
TO `analysten`;
```

## 7. Medallion Architecture

```mermaid
flowchart TD
    A[Datenquellen: APIs, CSV, DB, Kafka] --> B[Bronze: Rohdaten]
    B --> C[Silver: bereinigte und integrierte Daten]
    C --> D[Gold: fachlich aufbereitete Daten]
    D --> E[Reporting / Analytics]
```

| Schicht | Inhalt | Typische Operationen |
|---|---|---|
| Bronze | Rohdaten | Import, persistente Ablage |
| Silver | Bereinigte Daten | Validierung, Joins, Typkonvertierung, Deduplizierung |
| Gold | Fachliche Ergebnisse | Aggregationen, Kennzahlen, Reporting |

Die Medallion Architecture ist ein Entwurfsmuster, keine zwingende technische Vorgabe.

## 8. Entwicklungswerkzeuge

- Notebooks: interaktive Entwicklung mit Python, SQL und Markdown
- SQL Editor: SQL-Abfragen über SQL Warehouses
- Catalog Explorer: Navigation durch Datenobjekte, Metadaten und Berechtigungen
- Lakeflow Jobs: Definition, Ausführung und Überwachung automatisierter Abläufe
- Externe IDEs: VS Code, Git, Databricks Connect, CLI und SDK

## 9. Praktische Arbeitsweise mit SQL und Python

Beispiel einer Datenpipeline für Verkaufsdaten. Vorausgesetzt werden der Catalog training, die Schemas default, bronze, silver und gold, das Volume import und die CSV-Datei verkaeufe.csv mit passenden Spalten. Die Beispiele verwenden overwrite zur Demonstration; produktive Pipelines arbeiten häufig inkrementell.

### Import – Python

```python
df = (
    spark.read
    .option("header", True)
    .option("inferSchema", True)
    .csv("/Volumes/training/default/import/verkaeufe.csv")
)

df.write.format("delta").mode("overwrite").saveAsTable(
    "training.bronze.verkaeufe"
)
```

### Bereinigung – SQL

```sql
CREATE OR REPLACE TABLE training.silver.verkaeufe AS
SELECT
    verkauf_id,
    produkt,
    region,
    CAST(umsatz AS DECIMAL(12, 2)) AS umsatz
FROM training.bronze.verkaeufe
WHERE umsatz IS NOT NULL
  AND umsatz >= 0;
```

### Aggregation – PySpark

```python
from pyspark.sql import functions as F

df = spark.table("training.silver.verkaeufe")

result = (
    df.groupBy("region")
    .agg(
        F.sum("umsatz").alias("gesamtumsatz"),
        F.count("*").alias("anzahl")
    )
)

result.write.format("delta").mode("overwrite").saveAsTable(
    "training.gold.regionalumsatz"
)
```

### Analyse – SQL

```sql
SELECT *
FROM training.gold.regionalumsatz
ORDER BY gesamtumsatz DESC;
```

### Visualisierung

Die Gold-Tabelle kann von Databricks Dashboards, Power BI, Tableau oder eigenen Python-Anwendungen abgefragt werden.

Fiktive Beispieldaten:

| Region | Umsatz |
|---|---:|
| Süd | 185000 |
| Nord | 142000 |
| West | 119000 |
| Ost | 98000 |

## 10. Automatisierung und produktiver Betrieb

```mermaid
flowchart TD
    A[Trigger: täglich 02:00] --> B[Task 1: Import / Python]
    B --> C[Task 2: Bereinigung / SQL]
    C --> D[Task 3: Aggregation / PySpark]
    D --> E[Task 4: Qualitätsprüfung]
```

| Begriff | Bedeutung |
|---|---|
| Job | Automatisierter Verarbeitungsablauf |
| Task | Einzelner Ausführungsschritt |
| Dependency | Abhängigkeit zwischen Tasks |
| Trigger | Auslöser einer Job-Ausführung |
| Schedule | Zeitgesteuerte Ausführung |
| Retry | Wiederholung fehlgeschlagener Tasks |
| Auto Loader | Inkrementeller Import neu eintreffender Dateien |
| Lakeflow Spark Declarative Pipelines | Deklarative Datenpipelines, früher Delta Live Tables |
| Expectations | Regeln zur Datenqualität |
| Declarative Automation Bundles | Projekt- und Deployment-Beschreibungen, früher Databricks Asset Bundles |

## 11. Programmierschnittstellen

| Schnittstelle | Aufgabe |
|---|---|
| PySpark API | Verteilte Datenverarbeitung |
| Spark SQL | SQL innerhalb einer Spark-Anwendung |
| Databricks SQL | SQL-basierte Datenverarbeitung und Analytics |
| Delta Lake API | Programmatische Verwaltung von Delta-Tabellen |
| Databricks Connect | Remote-Ausführung von Spark-Code aus einer lokalen IDE |
| Databricks SQL Connector | SQL-Zugriff aus Python-Anwendungen |
| Databricks SDK | Programmatische Plattformverwaltung |
| REST API | Sprachunabhängiger Zugriff auf Plattformfunktionen |
| Databricks CLI | Verwaltung über die Kommandozeile |
| JDBC / ODBC | Datenbankähnlicher Zugriff |

### Vergleich SQL und PySpark

| Aufgabe | SQL | PySpark |
|---|---|---|
| Filtern | WHERE | filter() |
| Projektion | SELECT | select() |
| Aggregieren | GROUP BY | groupBy() |
| Sortieren | ORDER BY | orderBy() |
| Verknüpfen | JOIN | join() |
| Duplikate entfernen | DISTINCT | distinct() |
| Window Functions | OVER | Window |
| Tabelle lesen | SELECT FROM | spark.table() |
| Tabelle erzeugen | CREATE TABLE AS | saveAsTable() |

SQL und PySpark sind bei relationalen Operationen vielfach unterschiedliche Ausdrucksformen derselben Verarbeitungskonzepte.

## 12. Weitere Plattformkomponenten

| Komponente | Aufgabe |
|---|---|
| Lakeflow Connect | Integration externer Datenquellen |
| MLflow | Verwaltung von ML-Experimenten und Modellen |
| Mosaic AI | Entwicklung und Betrieb von KI-Anwendungen |
| Model Serving | Bereitstellung von Modellen |
| Vector Search | Ähnlichkeitssuche über Vektoren |
| Delta Sharing | Organisationsübergreifender Datenaustausch |
| AI/BI Dashboards | Visualisierung und Analyse |
| AI/BI Genie | Natürlichsprachliche Datenabfragen |

## 13. Empfohlener Lernpfad

1. Workspace und Compute: Free Edition, Notebooks, SQL Editor
2. Unity Catalog: Catalogs, Schemas, Tables, Volumes
3. Databricks SQL: DDL, DML, Joins, Aggregationen, Window Functions
4. Python und PySpark: DataFrames, SparkSession, Transformationen, Actions
5. Delta Lake: MERGE, Time Travel, Schema Evolution
6. Data Engineering: Medallion Architecture, ETL, ELT
7. Jobs und Pipelines: Automatisierung, Abhängigkeiten, Monitoring
8. Softwareentwicklung: VS Code, Git, Connect, SDK, Deployment
9. Performance und Governance: Partitionierung, Shuffle, Photon, Berechtigungen

Für die Schulung empfiehlt sich zunächst eine von Databricks unabhängige Spark- und PySpark-Einführung. Anschließend kann Databricks als Integrationsplattform vorgestellt werden. Delta Lake und Unity Catalog sind sinnvolle ergänzende Themen.

Die Free Edition eignet sich für viele Grundlagen; die Verfügbarkeit einzelner Funktionen hängt von den Einschränkungen der Edition ab. Die Beispiele wurden nicht in einer Databricks-Umgebung ausgeführt.

## 14. Weiterführende Ressourcen

- [Databricks Free Edition](https://www.databricks.com/learn/free-edition)
- [Databricks Dokumentation](https://docs.databricks.com/)
- [Apache Spark](https://spark.apache.org/)
- [PySpark API](https://spark.apache.org/docs/latest/api/python/)
- [Delta Lake](https://delta.io/)
- [Unity Catalog](https://www.unitycatalog.io/)
- [MLflow](https://mlflow.org/)
