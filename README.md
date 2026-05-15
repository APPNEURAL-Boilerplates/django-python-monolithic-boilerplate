# Django Python Monolithic Boilerplate

Production-ready Django monolithic boilerplate with Django REST Framework.

## Features

- Django 5.2+
- Django REST Framework
- SQLite (default, easily replaceable)
- Items CRUD example module
- Consistent JSON response envelope
- Health endpoint
- Tests with DRF APITestCase
- Docker & docker-compose
- Makefile

## Getting Started

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Scripts

| Script | Description |
|--------|-------------|
| `make install` | Install dependencies |
| `make migrate` | Run migrations |
| `make dev` | Run development server |
| `make test` | Run tests |
| `make docker-up` | Run with Docker Compose |

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | Service info |
| GET | `/health/` | Health check |
| GET | `/api/v1/items/` | List items |
| POST | `/api/v1/items/` | Create item |
| GET | `/api/v1/items/<id>/` | Get item |
| PATCH | `/api/v1/items/<id>/` | Update item |
| DELETE | `/api/v1/items/<id>/` | Delete item |

## Environment Variables

See `.env` for available variables.

```
SECRET_KEY=
DEBUG=True
ALLOWED_HOSTS=*
LOG_LEVEL=info
```
