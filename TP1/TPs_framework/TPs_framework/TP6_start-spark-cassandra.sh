cd spark
docker compose up -d
docker exec spark-history bash /opt/spark/sbin/start-history-server.sh
cd ../cassandra
docker compose up -d