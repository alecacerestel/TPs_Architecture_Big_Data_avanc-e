# TP1 : Installation and test

## Step 1 : Installation

### Step 1.1 : on MacOsX

1. Download [docker desktop](https://docs.docker.com/desktop/install/mac-install/)
2. Move Docker.app on your Applications folder
3. Launch Docker.app


### Step 1.2 : On windows

The information are [here](https://docs.docker.com/desktop/install/windows-install/)

- allow virtualisation
- install wsl2
- install docker 
- launch docker


## Step 2 : hub.docker.com

- create a count on [hub.docker.com](https://hub.docker.com)

You need it to have an acces on theit repositories


- images
- container
- commands
 - docker help : help
 - docker version : show the docker version information
 - docker ps : list active containers
 - docker ps -a : list all containers
 - docker run myimage : create and a run a new container from an image
 - docker run -d myimage : create and run a container in background and print container id 

## Step 3 : Launch docker

- launch docker.app 
<!-- - execute tutorial -->
- go to the Dashboard
- go to docker-hub

### Step 3.1 : Test hello-world


```Shell
docker run hello-world
docker ps
docker ps -a
docker images
```


### Step 3.2 : Test nginx

- launch nginx
- attach volume
- share a port

```Shell
docker run -d --name c1 nginx:latest
docker ps
```

or directly from the nginx image on Docker Desktop.

In the options, give your container a name, for example c2.

View the list of active containers.

- name a container (***--name myname***)
- remove un container actif ou non (***rm -f nom ou id***)
- remove le container au moment de son exit (***--rm***)
- spécifier un hostname ou un dns (***--hostname myhost --dns value***)
- run un terminal sur une debian (***-ti***)

```Shell
docker run nginx:latest
docker run -d nginx:latest
docker run -d --name c1 nginx:latest
docker ps
docker stop c1
docker ps -a
docker start c1
docker ps -a
docker rm -f c1
docker run -d -ti --name c1 nginx:latest
docker rm -f c1
docker run -ti --name c1 debian:latest
docker run -ti --rm --name c1 debian:latest
docker ps -a
docker run -ti --rm --name c1 --hostname host1 debian:latest
docker run -ti --rm --name c1 --hostname host1 --dns 8.8.8.8 debian:latest
docker run -d --name c1 nginx:latest
docker ps -a
docker ps -qa
docker rm -f $(docker ps -q)
docker ps
```


### Step 3.3 : Persister les données

attacher un volume local vers le volume du container

Sur mac, le volume est virtualisé. Il faut passer par Docker Desktop.

```Shell
docker volume create myginx
```


attacher un volume du container vers un volume docker

```Shell
docker volume create myginx
docker volume inspect myginx
sudo touch ./Desktop/data/toto

docker inspect --format "{{.Mounts}}" c1
  
  
docker rm -f c1
docker run -d --name c1 -v myginx:/usr/share/nginx/html/ nginx:latest
docker exec -ti c1 bash
docker run -d --name c3 --mount type=bind,source=/Users/laurentlecornu/Desktop/data,target=/usr/share/nginx/html nginx:latest
docker exec -ti c3 bash
```

### Step 3.4 : Les ports

```Shell
docker rm -f c1
docker run -d --name c1 -p 8080:80 nginx:latest
docker ps
docker run -d --name c2 -P nginx:latest
docker ps
docker run -d --name c3 --expose 8080 nginx:latest
docker ps
docker inspect c3
docker network ls
docker network inspect network_id_bridge
```

Dans votre browser, observer localhost:8080

Avant de poursuivre, il est nécessaire de faire le ménage. « Remove » est votre ami.

## Step 4 :	Utilisation de Docker Compose
Pour de plus amples informations sur Docker-Compose, voici le lien vers une playlist dédiée à docker-compose : https://www.youtube.com/playlist?list=PLn6POgpklwWqaC1pdx02SrrgOaL2ZL7G0

Docker compose utilise un fichier qui par défaut se nomme docker-compose.yml. Ces fichiers ont été pré-écrits. Vous les retrouverez dans les répertoires dc-yyy-zzz.

### 4.1 Démarrer docker desktop
•	Ouvrir docker.app 
•	Aller sur le Dashboard (choisir le menu)
•	Ouvrir un terminal (windows PowerShell pour windows)

### 4.2 Premiers pas
•	Lire docker-compose.yml (qui va utiliser une image alpine)

```Shell
version: "3"

services:
  myfirstservice:
    image: alpine
    restart: always
    container_name: MyAlpine
    entrypoint: ps aux
```

La commande docker-compose est dédiée au docker compose. N’oubliez pas que nous sommes toujours avec docker.

```Shell
cd dc-1-test
# pour Mac
docker-compose up -d
# pour Windows
docker compose up -d
```
Jeter un coup d’œil sur votre dashboard.

```Shell
docker ps
docker stop MyAlpine
docker ps
docker-compose logs
```

Effet du restart always

### Step 4.3 :	Et maintenant 2 services
On veut créer un applicatif composé d’un applicatif flask (python, avec une ouverture d’un port) et de l’autre d’une base de donnée redis.
On va démarrer un service nommé app et un service nommé redis

On utilisera 5 fichiers :
•	docker-compose.yml : orchestration
•	Dockerfile : créer image applicative
•	appl.py 
•	requirements.txt : liste des modules pip (pour l’image)
•	post-get.sh : script shell de test

Lire docker-compose.yml (qui va utiliser une image alpine)

```Shell
version: "3"
services:
  app:
    build: .
    image: flask-redis:1.0
    environment:
      - FLASK_ENV=development
    ports:
      - 5000:5000
  redis:
    image: redis:4.0.11-alpine
```

```Shell
cd dc-2-test
docker-compose up -d
```

Jeter un coup d’œil sur votre dashboard (containers et Volumes).

On peut lire le fichier post-get.sh

```Shell
./post-get.sh
```

Jeter un coup d’œil sur votre dashboard (Volumes).

```Shell
docker-compose stop
docker-compose ps
docker-compose start
docker-compose ps
docker-compose down
```

### Step 4.4 : Puis le réseau


```Shell
docker-compose up -d
docker network ls
```

On repère le bridge de dc-2-… spécifique à notre application

```Shell
docker-compose up -d
docker network ls
docker inspect dc-2-application_default
docker ps
docker exec -ti dc-2-application_app-1 sh
```

Dans le terminal de l’application, on regarde le reseau

```Shell
ping redis
nmap -PM -p 6379 redis
nmap -PM -p 80 redis
```

en dehors de l’application, redis n’est pas visible
```Shell
nmap -PM -p 6379 redis
```

On peut modifier le fichier docker-compose.yml afin d’intégrer une réseau

```Shell
version: "3"
services:
  app:
    build: .
    image: flask-redis:1.0
    environment:
      - FLASK_ENV=development
    ports:
      - 5000:5000
    networks:
      - backend
      - frontend
  redis:
    image: redis:4.0.11-alpine
    networks :
      - backend

networks:
  backend:
  frontend:
```

```Shell
docker-compose up -d
docker network ls
docker inspect dc-2-application_frontend
docker inspect dc-2-application_backend
```


### Step 4.5	Et enfin le volume partagé
Modifier le docker-compose.yml

```Shell
version: "3"
services:
  app:
    build: .
    image: flask-redis:1.0
    environment:
      - FLASK_ENV=development
    ports:
      - 5000:5000
    networks:
      - backend
      - frontend
    volumes
      - dbdata:/database
  redis:
    image: redis:4.0.11-alpine
    networks :
      - backend
    volumes
      - dbdata:/database


networks:
  backend:
  frontend:

volumes:
  dbdata:
    driver: local
    driver_opts:
      type: 'non'
      o: 'bind'
      device: 'monrepertoireamoi'
```

```Shell
docker-compose down
docker-compose up -d --build
docker ps
docker volume ls
docker inspect dc-3-volumes_dbdata
./post-get.sh
docker ps
docker exec -ti dc-3-volumes-app-1 sh
```

Vérifier le contenu de /database


