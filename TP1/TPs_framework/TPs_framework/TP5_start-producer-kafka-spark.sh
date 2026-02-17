cd producer
docker compose up -d
cd ../spark
docker compose up -d
docker exec spark-history bash /opt/spark/sbin/start-history-server.sh
cd ../kafka
docker compose up -d