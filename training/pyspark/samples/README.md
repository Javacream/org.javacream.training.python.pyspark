# Databricks Sample Datasets

## Motivation

Der Unity Catalog stellt unter dem Catalog `samples` Beispieldaten zur Verfügung. Tabellen können unmittelbar mit SQL oder PySpark gelesen werden. Ein Download, Upload oder eigenes Volume ist dafür nicht erforderlich. Der Catalog ist schreibgeschützt.

Die Übersicht orientiert sich an der öffentlichen Databricks-Dokumentation (Stand November 2026). Welche Schemas im konkreten Free-Edition-Workspace sichtbar sind, muss dort überprüft werden.

## Übersicht

| Schema | Fachlicher Hintergrund | Einsatz im Training |
| --- | --- | --- |
| nyctaxi | Taxifahrten | Statistik, Zeitreihen, Visualisierung |
| tpch | Handel und Lieferketten | Joins, Aggregationen, SQL |
| tpcds_sf1 | Einzelhandel über mehrere Vertriebskanäle (ca. 1 GB) | Data Warehouse, multidimensionale Analysen |
| tpcds_sf1000 | Großvariante von TPC-DS (ca. 1 TB), sofern verfügbar | Performance-Analysen |
| wanderbricks | Fiktive Reisebuchungsplattform | Kundenanalysen, verschachtelte Daten, Pipelines |
| databricks | Dateibasierte Beispiele im bereitgestellten Volume datasets | Datenimport, Pipelines |

## NYC Taxi — samples.nyctaxi

| Tabelle | Inhalt |
| --- | --- |
| trips | Einzelne Fahrten mit Abhol- und Ankunftszeit, Distanz, Fahrpreis und Postleitzahlen |

Fragestellungen: Wie verteilen sich Fahrtstrecken und Preise? Wie ändert sich die Nachfrage im Tagesverlauf? Gibt es auffällige Fahrten?

## TPC-H — samples.tpch

Standardisiertes Benchmark-Modell für analytische Abfragen (Databricks dokumentiert ca. 1 TB).

| Tabelle | Inhalt |
| --- | --- |
| customer | Kundenstammdaten |
| orders | Bestellköpfe |
| lineitem | Bestellpositionen |
| part | Artikelstammdaten |
| partsupp | Lieferanten je Artikel, Bestand und Einkaufspreis |
| supplier | Lieferantenstammdaten |
| nation | Länder |
| region | Weltregionen |

Wichtige Verknüpfungen:

- customer.c_custkey = orders.o_custkey
- orders.o_orderkey = lineitem.l_orderkey
- part.p_partkey = lineitem.l_partkey
- supplier.s_suppkey = lineitem.l_suppkey
- partsupp.ps_partkey und ps_suppkey bilden gemeinsam den Schlüssel zur Zuordnung von Artikel und Lieferant.
- customer.c_nationkey bzw. supplier.s_nationkey verweisen auf nation.n_nationkey; nation.n_regionkey auf region.r_regionkey.

Fragestellungen: Umsatz nach Kundensegment, Lieferantenvergleich, Bestellvolumen nach Region, Lieferverzögerungen.

## TPC-DS — samples.tpcds_sf1 und samples.tpcds_sf1000

Das standardisierte TPC-DS-Modell umfasst 24 Tabellen. Beide Skalierungsvarianten besitzen grundsätzlich dasselbe fachliche Schema. Die folgende Liste beschreibt das Standardmodell; die tatsächlich bereitgestellten Tabellen mit SHOW TABLES prüfen.

### Faktentabellen

| Tabelle | Inhalt |
| --- | --- |
| store_sales | Verkäufe im Ladengeschäft |
| store_returns | Rückgaben im Ladengeschäft |
| catalog_sales | Katalogverkäufe |
| catalog_returns | Katalogretouren |
| web_sales | Onlineverkäufe |
| web_returns | Onlineretouren |
| inventory | Lagerbestände |

### Dimensionstabellen

| Tabelle | Inhalt |
| --- | --- |
| call_center | Callcenter |
| catalog_page | Katalogseiten |
| customer | Kunden |
| customer_address | Kundenadressen |
| customer_demographics | Demografische Kundendaten |
| date_dim | Kalenderdaten |
| household_demographics | Haushaltsmerkmale |
| income_band | Einkommensgruppen |
| item | Artikel |
| promotion | Verkaufsaktionen |
| reason | Rückgabegründe |
| ship_mode | Versandarten |
| store | Filialen |
| time_dim | Tageszeiten |
| warehouse | Lager |
| web_page | Webseiten |
| web_site | Webshops |

Beispiel: store_sales referenziert item über ss_item_sk = i_item_sk und date_dim über ss_sold_date_sk = d_date_sk. So können Umsätze nach Produktkategorie und Jahr analysiert werden.

Für Übungen in der Free Edition bevorzugt tpcds_sf1 verwenden.

## Wanderbricks — samples.wanderbricks

[Fallstudie: Wanderbricks mit Python und SQL](wanderbricks.ipynb)


Synthetische Daten eines Ferienunterkunfts-Marktplatzes. Databricks dokumentiert unter anderem diese Tabellen:

| Tabelle | Inhalt |
| --- | --- |
| users | Reisende und Nutzerkonten |
| hosts | Vermieterprofile |
| properties | Unterkunftsangebote |
| destinations | Reiseziele |
| bookings | Reservierungen und Aufenthalte |
| payments | Zahlungsvorgänge |
| booking_updates | Änderungen des Buchungsstatus |
| reviews | Bewertungen |
| clickstream | Navigations- und Interaktionsereignisse |
| page_views | Seitenaufrufe |
| customer_support_logs | Supportfälle mit Nachrichten |

Buchungen verknüpfen Nutzer und Unterkünfte über user_id und property_id. Zahlungen und Statusänderungen beziehen sich auf booking_id. Geeignet für Buchungsanalysen, Bewertungen, Ereignisdaten und Change Data Capture.

## Dateibasierte Datensätze — samples.databricks

Dieses Schema enthält laut Dokumentation das Volume `datasets`, keine hier einzeln dokumentierten Tabellen. Es dient der Bereitstellung von Dateien. Für die tabellenbasierten Übungen in diesem Verzeichnis ist kein Volume erforderlich.

## Verfügbarkeit im eigenen Workspace prüfen

SQL:

```sql
SHOW CATALOGS;
SHOW SCHEMAS IN samples;
SHOW TABLES IN samples.nyctaxi;
DESCRIBE TABLE samples.nyctaxi.trips;
SELECT * FROM samples.nyctaxi.trips LIMIT 10;
```

PySpark im Databricks-Notebook:

```python
display(spark.sql("SHOW SCHEMAS IN samples"))

for row in spark.sql("SHOW SCHEMAS IN samples").collect():
    schema = row[0]
    print(schema)
    display(spark.sql(f"SHOW TABLES IN samples.`{schema}`"))

trips = spark.table("samples.nyctaxi.trips")
trips.printSchema()
display(trips.limit(10))
```

SHOW TABLES listet Tabellen und Views, jedoch keine Volumes. Die Abfragen verändern keine Daten.

## Hinweise zur Free Edition

- Serverless Compute verbinden.
- Große Tabellen möglichst früh filtern und nur benötigte Spalten auswählen.
- Keine vollständigen großen Tabellen mit collect() oder toPandas() in den lokalen Python-Prozess übertragen.
- LIMIT begrenzt die Ausgabe, garantiert aber nicht bei jeder Abfrage einen kleinen Scan.
- Schreiboperationen ausschließlich in eigenen Tabellen durchführen.
- Die konkrete Verfügbarkeit und Ausführung wurden nicht im Free-Edition-Workspace getestet.

## Weiterführende Dokumentation

- [Databricks Sample Datasets](https://docs.databricks.com/gcp/en/discover/databricks-datasets)
- [TPC-DS in Databricks](https://docs.databricks.com/gcp/en/sql/tpcds-eval)
- [Wanderbricks Dataset](https://docs.databricks.com/aws/en/discover/wanderbricks-dataset)
- [TPC-H Standard](https://www.tpc.org/tpch/)
- [TPC-DS Standard](https://www.tpc.org/tpcds/)
