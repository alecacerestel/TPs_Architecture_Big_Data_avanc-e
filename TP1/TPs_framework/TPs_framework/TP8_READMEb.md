# Spark Cluster with Docker & docker-compose(2021 ver.)

# General

A *docker-compose up* to mount the containers of an lambda architecture.

Another docker-compose will provide a container to simulatate data.

The Docker compose (for the lambda architecture) will create the following containers:

container|Exposed ports
---|---
spark-master|9080:8080 7077:7077
spark-worker-a|9081:8080 7002:7000
spark-master1|9095:8080 7088:7077
spark-worker1-a|7012:7000 9096:8080
kafdrop|19000:9000
zookeeper|2181:2181
kafka|9091:9091 9092:9092
cassandra1|9042:9042

Here, the container to simulate data.



container|Exposed ports
---|---
producer|8000:8000

![alt text](docker-containers.pdf "Docker containers")

# Installation

The following steps will make you run your spark cluster's containers.

## Pre requisites

* Docker installed

* Docker compose  installed

## Build images and run docker-compose

for the lambda architecture : 

```sh
cd lambda
docker-compose up -d
```

for the producer : 
```sh
cd ../producer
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

# Run Initialisation step

```sh
docker exec -it spark-master bash
```

Initialisation of cassandra

Tous les fichiers ptyhon se trouve dans apps (/opt/spark-apps dans le container)

```sh
/opt/spark# cd ../spark-apps
/opt/spark-apps# python3 TP8_cassandra.py
```
Kafka s'initalisera lors de lancement de la création des données.

To submit the app connect to one of the workers or the master and execute:

```sh
docker exec -it producer bash
/publisher# cd app
python TP8_kafka_data_producer 
```

On spark-master bash

```sh
bash speed_layer.sh
```

speed_layer_sh contient la commande suivante : 
```sh
spark-submit --master spark://spark-master:7077 \
--driver-memory 1G \
--executor-memory 1G \
/opt/spark-apps/TP3_exercice1_DataFrame.py
```

```sh
/opt/spark/bin/spark-submit --master spark://spark-master:7077 \
/opt/spark-apps/TP3_exercice1_DataFrame.py
```

```sh
python3 /opt/spark-apps/TP3_exercice1_DataFrame.py
```

![alt text](./images/pyspark-demo.png "Spark UI with pyspark program running")



# Summary

* We compiled the necessary docker image to run spark master and worker containers.

* We created a spark standalone cluster using 2 worker nodes and 1 master node using docker && docker-compose.

* Copied the resources necessary to run demo applications.

* We ran a distributed application at home(just need enough cpu cores and RAM to do so).

# Why a standalone cluster?

* This is intended to be used for test purposes, basically a way of running distributed spark apps on your laptop or desktop.

* This will be useful to use CI/CD pipelines for your spark apps(A really difficult and hot topic)

# Steps to connect and use a pyspark shell interactively

* Follow the steps to run the docker-compose file. You can scale this down if needed to 1 worker. 

```sh
docker exec -it tp3_docker-spark-worker-a bash
apt update
apt install python3-pip
pip3 install pyspark
pyspark
```

# What's left to do?

* Right now to run applications in deploy-mode cluster is necessary to specify arbitrary driver port.

* The spark submit entry in the start-spark.sh is unimplemented, the submit used in the demos can be triggered from any worker