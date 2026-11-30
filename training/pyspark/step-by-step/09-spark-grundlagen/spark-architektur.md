# Apache Spark – Architektur

## Grundidee

Spark ist eine Engine zur parallelen Verarbeitung von Daten. PySpark stellt die Python-API bereit. Spark ist weder eine Datenbank noch ein dauerhaft laufender Python-Interpreter. Daten liegen z. B. in Dateien, Objektspeichern oder relationalen Datenbanken.

## Komponenten

| Begriff | Aufgabe |
|---|---|
| SparkSession | Einstiegspunkt für DataFrames, SQL und Datenquellen |
| Driver | Führt die Anwendungssteuerung aus, plant Jobs und koordiniert Tasks |
| Executor | Führt Tasks aus und hält bei Bedarf Daten im Cache |
| Cluster Manager | Vergibt Ressourcen an Anwendungen |
| Standalone Master | Cluster Manager der eingebauten Standalone-Architektur |
| Worker | Standalone-Dienst auf einem Clusterknoten, startet Executors |

Ein Worker ist kein Executor: mehrere Anwendungen können auf einem Worker eigene Executor-Prozesse besitzen. Der Master führt nicht die fachlichen DataFrame-Berechnungen durch.

```mermaid
flowchart TD
    P[Python-Anwendung] --> D[Driver / SparkSession]
    D --> M[Standalone Master]
    M --> W1[Worker 1]
    M --> W2[Worker 2]
    W1 --> E1[Executor 1]
    W2 --> E2[Executor 2]
    D <--> E1
    D <--> E2
```

## Lokaler Modus und Cluster

- local[2]: Driver und lokale Ausführung in derselben JVM, bis zu zwei Task-Threads; kein eigener Master- oder Worker-Dienst. Bei Python-Code können zusätzliche Python-Prozesse beteiligt sein.
- local[*]: lokale Ausführung mit den verfügbaren logischen CPU-Kernen.
- spark://HOST:7077: Verbindung zu einem Standalone Master; Executors laufen auf Workern. PySpark-Anwendungen im Standalone-Modus werden im Client-Deploy-Modus gestartet.

In der aktuellen Trainingsumgebung laufen die Beispiele lokal. Ein externer Standalone-Cluster ist eine mögliche Erweiterung, nicht Voraussetzung. Beim Einsatz eines separaten Docker-Compose-Clusters müssen Driver und Executors gegenseitig erreichbar sein; ein veröffentlichter Master-Port allein genügt nicht. Dateipfade müssen für die ausführenden Prozesse erreichbar sein. Python- und Spark-Versionen müssen kompatibel sein.

## Weboberflächen

| UI | Standardport | Zweck |
|---|---|---|
| Application UI | 4040 | Jobs, Stages, Tasks, SQL-Pläne, Cache |
| Standalone Master UI | 8080 | Worker und Anwendungen |
| Standalone Worker UI | 8081 | Executor-Informationen eines Workers |
| History Server | 18080 | Auswertung gespeicherter Event Logs |

Die Application UI existiert nur während der Anwendung; bei belegtem Port kann Spark einen anderen wählen. Im Container ist eine Portweiterleitung erforderlich. Ein History Server setzt Event Logging und einen separat gestarteten Dienst voraus.

## Weiterführende Dokumentation

- [Cluster Mode Overview](https://spark.apache.org/docs/4.0.1/cluster-overview.html)
- [Spark Standalone Mode](https://spark.apache.org/docs/4.0.1/spark-standalone.html)
- [Monitoring and Instrumentation](https://spark.apache.org/docs/4.0.1/monitoring.html)
