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

    from cassandra.cluster import Cluster
    clstr=Cluster(['cassandra1'])
    session=clstr.connect()

    qry=''' 
    CREATE KEYSPACE IF NOT EXISTS demo 
    WITH replication = {
        'class' : 'SimpleStrategy',
        'replication_factor' : 1
    };'''
	
    session.execute(qry) 

    qry=''' 
    CREATE TABLE IF NOT EXISTS demo.batchessai (
        item TEXT,
        valeur float,
        time_stamp TIMESTAMP,
        PRIMARY KEY (item, time_stamp)
    );'''

    session.execute(qry) 

    capteurSchema = StructType([
                StructField("date",StringType(),False),
                StructField("valeur",FloatType(),False)
            ])

    spark = SparkSession.builder\
        .appName("Spark-Kafka-Cassandra")\
        .master("spark://spark-master:7077")\
        .getOrCreate()


    spark.sparkContext.setLogLevel("ERROR")

    topic = sys.argv[1]

    timeseries_path = "./parquet_data_file/item=capteur_1/year=2025/month=3/day=20/hour=20/*"
    df1 = spark.read.parquet(timeseries_path)

    df1.printSchema()

    df2 = df1.select(mean(df1.valeur).alias("valeur"))
    df2 = df2.withColumn("item",lit("capteur_1"))
    df2 = df2.withColumn("time_string",lit("2025-03-20 20:00:00"))
    df2 = df2.withColumn("time_stamp", to_timestamp('time_string','yyyy-MM-dd HH:mm:ss')).drop('time_string')

    df2.printSchema()

    df2.write\
       .format("org.apache.spark.sql.cassandra")\
       .mode('append')\
       .options(table="batchessai", keyspace="demo").save()

   
if __name__ == "__main__":
    main()
