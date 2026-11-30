# Block 16 – Machine Learning

## Motivation

Aus bekannten Diamantenpreisen soll ein Modell lernen, den Preis weiterer Diamanten anhand ihrer Eigenschaften zu schätzen. Machine Learning lernt Zusammenhänge aus Beispieldaten, statt jede fachliche Regel manuell zu formulieren.

## Lernziele

Einfache und multiple lineare Regression mit Spark MLlib durchführen, Modelle trainieren, anwenden und anhand separater Testdaten bewerten.

## Grundlagen und relevante Begriffe

Überwachtes Lernen verwendet bekannte Zielwerte: Regression sagt numerische Werte voraus, Klassifikation Kategorien. Unüberwachtes Lernen sucht Strukturen ohne bekannte Zielwerte, beispielsweise Cluster.

Bei einfacher linearer Regression gilt: prediction = intercept + slope * carat. Multiple Regression verwendet mehrere Merkmale. Die Koeffizienten werden so bestimmt, dass bei gewöhnlicher kleinster Quadrate der quadratische Vorhersagefehler auf den Trainingsdaten minimiert wird.

| Begriff | Bedeutung |
|---|---|
| Feature | Eingangsmerkmal, etwa carat |
| Label | Bekannter Zielwert, etwa price |
| VectorAssembler | Fasst numerische Merkmale zu einem Vektor zusammen |
| Estimator | Lernt mit fit() ein Modell |
| Transformer | Verarbeitet Daten mit transform() |
| Pipeline | Verbindet Verarbeitungsschritte und Modell |
| RMSE | Wurzel des mittleren quadratischen Fehlers, in Preiseinheiten |
| R² | Bestimmtheitsmaß relativ zur Vorhersage des Mittelwerts |

Trainingsdaten dienen dem Lernen, Testdaten der unabhängigen Bewertung. Overfitting bedeutet, dass ein Modell Trainingsdaten gut beschreibt, aber auf neuen Daten schlecht abschneidet.

## Programmierung mit PySpark

```python
from pyspark.ml import Pipeline
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.regression import LinearRegression
from pyspark.ml.evaluation import RegressionEvaluator

train, test = diamonds.randomSplit([0.8, 0.2], seed=42)
assembler = VectorAssembler(inputCols=["carat"], outputCol="features")
regression = LinearRegression(labelCol="price")
model = Pipeline(stages=[assembler, regression]).fit(train)
predictions = model.transform(test)
print(RegressionEvaluator(labelCol="price", metricName="rmse")
      .evaluate(predictions))
```

Für multiple Regression werden weitere numerische Features ergänzt. Das Vergleichsnotebook zeigt SQL-Funktionen regr_slope und regr_intercept sowie die explizite Vorhersageformel. Python bietet mit fit(), transform() und Pipelines eine besser wiederverwendbare Modellabstraktion.

## Hinweise für die Praxis

Ein kleinerer RMSE ist bei identischen Testdaten besser; R² kann auf Testdaten negativ sein. Testdaten nicht wiederholt zur Modellauswahl verwenden; dafür gegebenenfalls Validierungsdaten nutzen. Korrelation ist keine Kausalität. Lineare Modelle können unrealistische negative Preise liefern und außerhalb des beobachteten Bereichs schlecht vorhersagen. Die MLlib-Unterstützung in Databricks Free Edition / Serverless ist noch nicht praktisch verifiziert; lokale Spark-Ausführung ist eine Alternative.

## Beispiele und Notebooks

- [diamonds_regression.ipynb](src/notebook/diamonds_regression.ipynb): Preisvorhersage anhand des Diamonds-Datensatzes aus Block 09.

- [diamonds_regression_python_vs_sql.ipynb](src/notebook/diamonds_regression_python_vs_sql.ipynb): Vergleich einfacher linearer Regression mit Spark SQL und PySpark MLlib als Motivation „Warum Python?“; Modellparameter und Vorhersagen.

## Ausführung

Allgemeine Hinweise: [Trainingsmaterialien](../README.md).

Notebook über den Databricks Git Folder öffnen. Die SparkSession `spark` wird bereitgestellt. Die CSV wird direkt aus dem Repository gelesen. Voraussetzung ist Compute mit Unterstützung für `pyspark.ml`; die Ausführung in Free Edition / Serverless ist noch nicht verifiziert. Alternativ lokal mit einer SparkSession und Pandas/Matplotlib ausführen; `display` gegebenenfalls durch `print` ersetzen.

## Weiterführende Dokumentation

[MLlib Guide](https://spark.apache.org/docs/4.0.1/ml-guide.html)
