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

#         .master("spark://spark-master:7077")\

    spark = SparkSession.builder\
        .appName("Spark-Kafka-parquet")\
        .master("spark://spark-master:7077")\
        .config("spark.jars.packages","org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.4")\
        .getOrCreate()


    spark.sparkContext.setLogLevel("ERROR")

    topic = sys.argv[1]

    df = spark\
        .readStream\
        .format("kafka")\
        .option("kafka.bootstrap.servers", "kafka:29092")\
        .option("subscribe", topic)\
        .option("delimeter",",")\
        .option("startingOffsets", "latest")\
        .load()

    df1 = df.selectExpr("CAST(value AS STRING)").select(from_json(col("value"),capteurSchema).alias("data")).select("data.*")

    df1 = df1.withColumn("time_stamp",to_timestamp(col('date'), "yyyy-MM-dd HH:mm:ss")).withColumn("id",uuid_udf()).withColumn("item",lit("capteur_1")).withColumn("year", year(col("time_stamp"))).withColumn("month", month(col("time_stamp"))).withColumn("day", dayofmonth(col("time_stamp"))).withColumn("hour", hour(col("time_stamp"))).drop("date")


    # Group by category and count events in a sliding window
    df1.printSchema()

    def writeToParquet(writeDF, epochId):
        writeDF.write \
            .format("parquet")\
            .partitionBy("item","year", "month", "day", "hour")\
            .mode('append')\
            .parquet('parquet_data_file')

    df1.writeStream\
        .foreachBatch(writeToParquet)\
        .outputMode("append")\
        .trigger(processingTime="600 seconds")\
        .option("checkpointLocation", "./checkpoint")\
        .start()\
        .awaitTermination()

   

if __name__ == "__main__":
    main()

