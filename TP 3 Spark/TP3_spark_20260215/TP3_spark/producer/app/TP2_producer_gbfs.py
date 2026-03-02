import json
import time
import urllib.request
import json
from datetime import datetime
from kafka import KafkaProducer 
from kafka.admin import KafkaAdminClient, NewTopic

def main():
    """_summary_
    
    Returns:
        _type_: _description_
    """    
    # plus besoin de clef
    # lecture d'un gbfs``
    # etat des stations à Lyon
    url = "https://api.cyclocity.fr/contracts/lyon/gbfs/station_status.json"

    # topic = sys.argv[1]
    topic = 'velib-stations'
    
    admin = KafkaAdminClient(bootstrap_servers="broker-1:29092", client_id="topic_creator")
    server_topics = admin.list_topics()

    topic = "velib-stations"
    num_partition = 1

    print(server_topics)
    # création du topic si celui-ci n'est pas déjà créé
    if topic not in server_topics:
        try:
            print("create new topic :", topic)

            topic1 = NewTopic(name=topic,
                             num_partitions=num_partition,
                             replication_factor=1)
            admin.create_topics([topic1])
        except Exception:
            print("error")
            pass
    else:
        print(topic,"est déjà créé")

    producer = KafkaProducer(
        bootstrap_servers=['broker-1:29092'],
        api_version=(3, 7, 0))

    while True:
        response = urllib.request.urlopen(url)
        stations = json.loads(response.read().decode())
   
        print(len(stations))
        for station in stations['data']['stations']:
            print(station)
            producer.send(topic, json.dumps(station).encode())
            
        print("{} Produced {} station records".format(datetime.fromtimestamp(time.time()), len(stations)))
        time.sleep(60)

if __name__ == "__main__":
    main()
