all:
	@echo "make config       # Génère les fichiers de configuration"
	@echo "make requirements # Installe les dépendances"
	@echo "make up           # Démarre PostgreSQL et pgAdmin"
	@echo "make clean        # Arrête/supprime l'environnement"

config:
	@./config/setup.sh

requirements:
	@pip install --upgrade pip
	@pip install -r ./config/requirements.txt

up:
	@docker compose -f ./config/docker-compose.yml up -d --build

down:
	@docker compose -f ./config/docker-compose.yml down

connect:
	docker exec -ti postgres psql -U xuluu -d piscineds -h localhost -W

remove_containers:
	@docker stop $$(docker ps -qa)
	@docker rm -f $$(docker ps -aq)
	@docker rmi $$(docker images -aq)

remove_myenv:
	@rm -rf myenv
	@rm -rf ./src/__pycache__

remove_config:
	@rm -f ./config/.env
	@rm -f ./config/database.init

clean: remove_myenv remove_containers remove_config

.PHONY: config requirements up down connect remove_containers remove_myenv remove_config clean
