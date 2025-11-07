# Event Backend

Minimal Django + DRF backend for event management with JWT auth.

## Setup

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Or with Docker:

```bash
docker-compose up --build
```

## Endpoints

- POST `/api/auth/signup/`
- POST `/api/auth/login/`
- GET `/api/events/` (public)
- POST `/api/events/` (authenticated)
- GET `/api/events/{id}/` (public)
- PATCH/PUT/DELETE `/api/events/{id}/` (owner only)
- POST `/api/events/{id}/attend/` (authenticated)
