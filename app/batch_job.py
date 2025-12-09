from pyspark.sql import SparkSession
from pyspark.sql.functions import sum

# Création d'une session Spark pour le traitement batch
spark = SparkSession.builder.appName("BatchLayer").getOrCreate()

# Lecture des données historiques depuis le fichier JSON
# Ces données représentent toutes les transactions passées
df = spark.read.json("/app/datasets/transactions.json")

# Affichage des données brutes pour vérification
print("=== Données historiques ===")
df.show()

# Agrégation par client : calcul de la somme totale des montants par client
# Cette vue batch représente l'état historique précis
batch_view = df.groupBy("customer").agg(sum("amount").alias("sum(amount)"))

# Affichage de la vue batch
print("=== Batch View (Vue historique agrégée) ===")
batch_view.show()

# Sauvegarde de la vue batch dans un répertoire de sortie
# Dans un système réel, cela pourrait être HDFS, S3, etc.
batch_view.write.mode("overwrite").json("/app/batch_output")

print("=== Batch View sauvegardée dans /app/batch_output ===")

# Arrêt de la session Spark
spark.stop()

