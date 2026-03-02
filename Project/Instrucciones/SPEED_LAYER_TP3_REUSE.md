# Speed Layer - Elementos Reutilizados del TP3

## código Reutilizado Directamente

### 1. SparkSession Pattern
**Fuente:** `TP3_exercice1_DataFrame.py` (líneas 8-12)
```python
# TP3 Original:
sc = SparkSession.builder \
    .appName("TP3") \
    .master("spark://spark-master:7077") \
    .getOrCreate()

# Adaptado en speed_layer.py:
spark = SparkSession.builder \
    .appName("SpeedLayer") \
    .master("spark://spark-master:7077") \
    .config("spark.jars.packages", "kafka+cassandra packages") \
    .getOrCreate()
```

### 2. WithColumn Conditional Logic
**Fuente:** `TP3_exercice1_DataFrame.py` (líneas 22-26)
```python
# TP3 Original:
RDD_D = RDD_C.withColumn('D', RDD_C.C > 0)

# Adaptado en speed_layer.py:
df_transformed = df_parsed.withColumn(
    'status_color',
    F.when(F.col('current_speed') > F.col('speed_limit'), 'RED')
     .otherwise('GREEN')
)
```

### 3. Spark-Submit Command Structure
**Fuente:** `TP3_exec-spark.sh` (líneas 3-4)
```bash
# TP3 Original:
docker exec spark-master /opt/spark/bin/spark-submit \
  --master spark://spark-master:7077 \
  --driver-memory 1G --executor-memory 1G \
  /opt/spark-apps/TP3_exercice1_DataFrame.py

# Adaptado en exec-speed-layer.sh:
docker exec spark-master /opt/spark/bin/spark-submit \
  --master spark://spark-master:7077 \
  --driver-memory 1G --executor-memory 1G \
  --packages "kafka+cassandra" \
  /opt/datalake/speed_layer.py
```

### 4. Memory Configuration Pattern
**Fuente:** `TP3_exercice1_RDD.py` (líneas 11-12)
```python
# TP3 Original:
conf = SparkConf().set("spark.driver.memory", "1g").set("spark.executor.memory", "1g")

# Aplicado en speed_layer.py y exec-speed-layer.sh:
--driver-memory 1G --executor-memory 1G
```

## 🆕 Código Nuevo (No en TP3)

1. **Kafka Streaming:** `readStream.format("kafka")`
2. **StructType Schema:** Para parsear JSON
3. **Dual Streaming Output:** `writeStream` con Cassandra + Parquet
4. **CheckpointLocation:** Para recovery de streaming
5. **Maven Packages:** Kafka y Cassandra connectors

## 🚀 Uso

```bash
# Hacer ejecutable
chmod +x exec-speed-layer.sh

# Ejecutar
./exec-speed-layer.sh
```

## 📊 Outputs

1. **Cassandra:** `traffic.traffic_realtime` (serving layer)
2. **Parquet:** `/opt/datalake/raw/traffic_data/` (master dataset)

## 🔗 Arquitectura Lambda

- **Speed Layer:** Este script (tiempo real)
- **Batch Layer:** Siguiente prompt (histórico)
- **Serving Layer:** Cassandra (consultas)