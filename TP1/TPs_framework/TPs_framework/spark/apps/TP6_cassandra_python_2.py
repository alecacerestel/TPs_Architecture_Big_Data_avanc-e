from cassandra.cluster import Cluster
clstr=Cluster(['172.18.0.3'])

session=clstr.connect()
# session.execute("create keyspace mykeyspace with replication={'class': 'SimpleStrategy', 'replication_factor' : 3};")

qry= '''
create table mykeyspace.etudiants (EtudiantID int, Nom text, Age int, Note int, primary key(EtudiantID));'''

# session.execute(qry)

session.execute("insert into mykeyspace.etudiants (EtudiantID, Nom, Age, Note) values (1, 'Doe',20, 15);")

rows=session.execute("select * from mykeyspace.etudiants;")

for row in rows:
    print('EtudiantID: {} Nom:{} Age:{} Note:{}'.format(row[0],row[1], row[2], row[3]))

rows=session.execute("select * from mykeyspace.etudiants WHERE age>20 allow filtering;")

