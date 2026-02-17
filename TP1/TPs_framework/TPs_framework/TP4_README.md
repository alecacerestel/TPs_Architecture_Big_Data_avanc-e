# Spark Cluster or Spark Standalone with Docker & docker-compose

# General

A simple spark standalone cluster for your testing environment purposses. A *docker-compose up* away from you solution for your spark development environment.

The Docker compose will create the following containers (*docker-compose_master_2_workers.yml* :

container|Exposed ports
---|---
spark-master|9090 7077
spark-worker-1|9091
spark-worker-2|9092

or

The Docker compose will create the following containers (*docker-compose.yml* :

container|Exposed ports
---|---
spark-master|9090 7077

A *spark-submit* on python file is able to use *--deploy-mode cluster* only with *--master yarn*.


# Installation

The following steps will make you run your spark cluster's containers.

```sh
$ cd ./spark
```

* Docker compose  installed

## Run the docker-compose

The final step to create your test cluster will be to run the compose file:

```sh
$ docker-compose up -d
```
(just 1 master)

or

```sh
$ docker-compose up -f docker-compose-test.yml -d
``` 
(for the cluster 1 master - 2 workers)

we need a terminal to netcat words

```sh
$ cd ../consumer
```

* Docker compose  installed

Create the consumer producer based on python:3.11-alpine

```sh
$ docker-compose up -d
```


# Binded Volumes

To make app running easier I've shipped two volume mounts described in the following chart:

Host Mount|Container Mount|Purposse
---|---|---
apps|/opt/spark-apps|Used to make available your app's jars on all workers & master
data|/opt/spark-data| Used to make available your app's data on all workers & master

This is basically a dummy DFS created from docker Volumes...(maybe not...)


# Run Sample applications

Open a terminal on consumer terminal and netcat on port 9999 

```sh
$ cd producer
     $ docker exec -ti producer bash
     af0e10139946:/producer# nc -lk -p 9999
 ```  
 
 and write words.  

We will submit some python file on spark-master.

Check the 9999 port.

```sh
$ docker exec -ti spark-master bash root@3e6daf65a327:/opt/spark
# nc producer 9999 
mot1
mot2
mot3
```

And try the following python files.

```sh
/opt/spark/bin/spark-submit --master spark://spark-master:7077 \
--driver-memory 1G \
--executor-memory 1G \
/opt/spark-apps/TP4_exercice1_SparkStreaming_part1.py
```

```sh
/opt/spark/bin/spark-submit --master spark://spark-master:7077 \
--driver-memory 1G \
--executor-memory 1G \
/opt/spark-apps/TP4_exercice1_SparkStreaming_part2.py
```

```sh
/opt/spark/bin/spark-submit --master spark://spark-master:7077 \
--driver-memory 1G \
--executor-memory 1G \
/opt/spark-apps/TP4_exercice1_SparkStreaming_part3.py
```

```sh
/opt/spark/bin/spark-submit --master spark://spark-master:7077 \
--driver-memory 1G \
--executor-memory 1G \
/opt/spark-apps/TP4_exercice1_SparkStreaming_part4.py
```


```sh
/opt/spark/bin/spark-submit --master spark://spark-master:7077 \
--driver-memory 1G \
--executor-memory 1G \
/opt/spark-apps/TP4_exercice1_SparkStreaming_part5.py
```
