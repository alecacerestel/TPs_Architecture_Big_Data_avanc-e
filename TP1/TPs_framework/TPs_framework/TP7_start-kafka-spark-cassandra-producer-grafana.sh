cd kafka
docker compose up -d
cd ../spark
docker compose up -d
cd ../cassandra
docker compose up -d
cd ../grafana
docker compose up -d
cd ../producer
docker compose up -d