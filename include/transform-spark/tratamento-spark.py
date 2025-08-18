from pyspark.sql import SparkSession

spark = SparkSession.builder.master("local[*]").appName('teste').getOrCreate()


# Teste
df = spark.createDataFrame([(1, "Matheus"), (2, "Airflow")], ["id", "nome"])
df.show()
