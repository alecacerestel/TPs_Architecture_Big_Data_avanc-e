# Spark and Kafka cluster with Docker & docker-compose

# General

A simple spark standalone cluster for your testing environment purposses. A *docker-compose up* away from you solution for your spark development environment.

The Docker compose will create the following containers:

container|Exposed ports
---|---
spark-master|9080 7077
spark-worker-1|9081
spark-worker-2|9082
kafdrop|19000
zookeeper|2181
kafka|9091, 9092



# Installation

The following steps will make you run your spark cluster's containers.

## Pre requisites

* Docker compose  installed

## Run the docker-compose

The final step to create your test cluster will be to run the compose file:

```sh
cd ./kafka-spark-streamiing
docker-compose up -d
```

# Resource Allocation 

This cluster is shipped with three workers and one spark master, each of these has a particular set of resource allocation(basically RAM & cpu cores allocation).

* The default CPU cores allocation for each spark worker is 1 core.

* The default RAM for each spark-worker is 1024 MB.

* The default RAM allocation for spark executors is 256mb.

* The default RAM allocation for spark driver is 128mb

* If you wish to modify this allocations just edit the env/spark-worker.sh file.

# Binded Volumes

To make app running easier I've shipped two volume mounts described in the following chart:

Host Mount|Container Mount|Purposse
---|---|---
apps|/opt/spark-apps|Used to make available your app's jars on all workers & master
data|/opt/spark-data| Used to make available your app's data on all workers & master

This is basically a dummy DFS created from docker Volumes...(maybe not...)

# Run Sample applications

```sh
docker exec -it kafka bash
```

```sh
$ ( zcat nycTaxiRides.gz \
  | split -l 10000 --filter="kafka-console-producer \
--broker-list kafka:29092 --topic taxirides; sleep 0.2" \
 > /dev/null ) &

$ ( zcat nycTaxiFares.gz \
  | split -l 10000 --filter="kafka-console-producer \
  --broker-list kafka:29092 --topic taxifares; sleep 0.2" \
  > /dev/null ) &
```


To submit the app connect to one of the workers or the master and execute:
```sh
docker exec -it spark-master bash
```

```sh
$ kafka-console-consumer \
  --bootstrap-server kafka:29092 --topic taxirides --from-beginning
$ kafka-console-consumer \
  --bootstrap-server kafka:29092 --topic taxifares –from-beginning
```

```sh
$ spark-submit   --master local --driver-memory 1g   --num-executors 1 --executor-memory 1g   --packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0   kafka_spark.py
```
or
```sh
$ spark-submit   --packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0   kafka_spark.py
```