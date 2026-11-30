"""Training demonstration; run locally with Databricks Connect."""

import os
from databricks.connect import DatabricksSession


def main():
    spark = DatabricksSession.builder.host('https://dbc-a491998e-9d47.cloud.databricks.com').token('dapidfbda2dae53c8d39ae10a5d815d67a23').serverless(True).getOrCreate()
    try:
        print("Spark version:", spark.version)
        print("Execution mode: Databricks Connect")
        people = spark.createDataFrame([("Ada", 36), ("Grace", 29), ("Linus", 17)], ["name", "age"])
        people.show()
        print("Number of records:", people.count())
        print("Columns:", people.columns)

        people.createOrReplaceTempView("people")
        spark.sql("SELECT name, age FROM people WHERE age >= 18 ORDER BY name").show()
    finally:
        spark.stop()


if __name__ == "__main__":
    main()
