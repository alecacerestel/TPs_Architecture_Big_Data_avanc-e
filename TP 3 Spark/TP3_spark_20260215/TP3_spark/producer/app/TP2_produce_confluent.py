from confluent_kafka import Producer

p = Producer({
    'bootstrap.servers': 'broker:29092',
    'client.id': 'python-producer'
})

def delivery_report(err, msg):
    if err is not None:
        print(f'Échec de livraison : {err}')
    else:
        print(f'Message livré à {msg.topic()} [{msg.partition()}]')

p.produce('mon-topic', key='cle', value='hello kafka 4.0', callback=delivery_report)
p.flush()