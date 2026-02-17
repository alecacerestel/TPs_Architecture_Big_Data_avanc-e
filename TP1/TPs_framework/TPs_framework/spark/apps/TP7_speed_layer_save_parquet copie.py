"""
Demo Spark Structured Streaming + Apache Kafka + Cassandra
"""

from pyspark.sql import SparkSession
from pyspark.sql.types import StructType,StructField,LongType,IntegerType,FloatType,StringType
from pyspark.sql.functions import split,sum,from_json,col
from pyspark.sql.functions import *

import sys
import uuid

def generate_uuid():
    """
    Generating UUID for tracking what spark does every step (only needed for validation)
    str(uuid.uuid4())
    :return: UUID
    """
    return str(uuid.uuid4())

uuid_udf = udf(generate_uuid, StringType())


def main():



    # capteurSchema = StructType([
    #            StructField("date",StringType(),False),
    #            StructField("numero",IntegerType(),False),
    #            StructField("capteur",StringType(),False),
    #            StructField("valeur",FloatType(),False)
    #        ])

    capteurSchema = StructType([
                StructField("date",StringType(),False),
                StructField("valeur",FloatType(),False)
            ])

    spark = SparkSession.builder \
        .appName("Spark-Kafka-Cassandra") \
        .config("spark.jars.packages","org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.1") \
        .getOrCreate()


    spark.sparkContext.setLogLevel("ERROR")

    topic = sys.argv[1]

    df = spark \
        .readStream \
        .format("kafka") \
        .option("kafka.bootstrap.servers", "kafka:29092") \
        .option("subscribe", topic) \
        .option("delimeter",",") \
        .option("startingOffsets", "latest") \
        .load()

    df1 = df.selectExpr("CAST(value AS STRING)").select(from_json(col("value"),capteurSchema).alias("data")).select("data.*")

    df1 = df1.withColumn("time_stamp",to_timestamp(col('date'), "yyyy-MM-dd HH:mm:ss")).withColumn("id",uuid_udf()).withColumn("item",lit("capteur 1")).drop("date")


    df1.printSchema()

    def writeToParquet(writeDF, epochId):
        writeDF.write \
            .mode('append')\
            .parquet('parquet_data_file')


    df1.writeStream \
        .foreachBatch(writeToParquet) \
        .outputMode("update") \
        .start()\
        .awaitTermination()
   

if __name__ == "__main__":
    main()




from pyspark import SparkContext
from pyspark.streaming import StreamingContext

# Initialisation de Spark et du contexte de streaming
sc = SparkContext("local[2]", "VariationCalculation")
ssc = StreamingContext(sc, 10)  # Délai de 10 secondes entre les batches

# Création d'un DStream simulé (par exemple, d'un fichier ou d'un socket)
# Ici, on suppose qu'on reçoit des données sous forme de tuples (clé, valeur)
stream = ssc.socketTextStream("localhost", 9999)

# Transformation de la donnée pour avoir une clé et une valeur
# Supposons que les valeurs envoyées sont des nombres
def parse_data(line):
    # Ici on suppose que la donnée est sous forme "clé:valeur"
    parts = line.split(":")
    return (parts[0], int(parts[1]))

parsed_stream = stream.map(parse_data)

# Fonction de mise à jour de l'état pour calculer la variation
def update_function(new_values, running_count):
    # new_values sont les nouvelles valeurs reçues dans ce batch
    # running_count est l'état précédent (le total ou la dernière valeur connue)
    total = sum(new_values)  # Somme des nouvelles valeurs pour cette clé

    if running_count is None:
        return total  # Si c'est la première valeur, on initialise avec la somme
    else:
        variation = total - running_count  # Calcul de la variation
        return total  # Mise à jour de l'état pour le prochain batch

# Utilisation de updateStateByKey pour maintenir l'état à travers les batches
state_stream = parsed_stream.updateStateByKey(update_function)

# Affichage des résultats à chaque batch
state_stream.pprint()

# Démarrer le streaming
ssc.start()
ssc.awaitTermination()









