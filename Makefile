.PHONY: install dev test build migrate docker-up

install:
	pip install -r requirements.txt

migrate:
	python manage.py migrate

migrations:
	python manage.py makemigrations

dev:
	python manage.py runserver

test:
	python manage.py test

build:
	docker build -t django-python-monolithic-boilerplate .

docker-up:
	docker compose up --build
