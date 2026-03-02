# Rennes Traffic Producer Instructions

## Overview
The producer.py script fetches traffic data from Rennes Metro API and sends it to Kafka every 3 minutes.

## Running the Producer

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set environment variables (optional):**
   ```bash
   export KAFKA_BROKER=localhost:9092
   export KAFKA_TOPIC=rennes_traffic
   export FETCH_INTERVAL=180
   ```

3. **Run the producer:**
   ```bash
   python producer.py
   ```

## Manual Kafka Topic Creation

If Kafka auto-creation is disabled, create the topic manually:

### Step 1: Access Kafka container
```bash
docker exec -it etat-du-trafic-en-temps-reel-rennes-metropole-kafka-1 bash
```

### Step 2: Create the topic inside container
```bash
kafka-topics --create \
  --bootstrap-server localhost:9092 \
  --topic rennes_traffic \
  --partitions 3 \
  --replication-factor 1
```

### Step 3: Verify topic creation
```bash
kafka-topics --list --bootstrap-server localhost:9092
```

### Step 4: Check topic details
```bash
kafka-topics --describe \
  --bootstrap-server localhost:9092 \
  --topic rennes_traffic
```

## Testing the Producer

### View messages in Kafka topic:
```bash
docker exec -it etat-du-trafic-en-temps-reel-rennes-metropole-kafka-1 bash

kafka-console-consumer \
  --bootstrap-server localhost:9092 \
  --topic rennes_traffic \
  --from-beginning \
  --max-messages 5
```

## Configuration Options

The producer uses these environment variables:

- `KAFKA_BROKER`: Kafka server address (default: localhost:9092)
- `KAFKA_TOPIC`: Topic name (default: rennes_traffic)  
- `FETCH_INTERVAL`: Seconds between API calls (default: 180)
- `API_LIMIT`: Max records per API call (default: 100)

## Data Schema

Each message contains:
- `timestamp`: Current time when record was processed
- `street_name`: Street name from API (denominacion field)
- `current_speed`: Average vehicle speed
- `speed_limit`: Maximum allowed speed (vitesse_maxi)
- `lat`: Latitude coordinate
- `lon`: Longitude coordinate
- `status`: Traffic status (freeFlow, congested, etc.)

## Troubleshooting

1. **Kafka connection error**: Check if Kafka container is running
2. **API errors**: Check internet connection and API availability
3. **Missing topic**: Create topic manually using instructions above
4. **Permission errors**: Ensure Kafka has proper permissions