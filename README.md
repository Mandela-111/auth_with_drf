# Django REST Framework Authentication API

A small Django REST Framework project that provides token-based user
registration and login endpoints for a client application. It is intended as
a straightforward starting point for experimenting with authentication from a
web or mobile frontend.

## Features

- User registration with username, email, password, and password confirmation
- Case-insensitive username and email normalization
- Token creation and reuse through Django REST Framework's token authentication
- User login with credential validation
- Protected endpoint for verifying an authentication token
- SQLite database for local development

## Tech stack

- Python
- Django 6.1
- Django REST Framework 3.18
- SQLite

## Getting started

### 1. Clone the repository

```bash
git clone <repository-url>
cd auth
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up the database

```bash
python manage.py migrate
```

### 5. Start the development server

```bash
python manage.py runserver
```

The API is then available at `http://127.0.0.1:8000/`.

## API endpoints

| Method | Endpoint | Description | Authentication |
| --- | --- | --- | --- |
| `POST` | `/register` | Create a user and return an API token | None |
| `GET` | `/register` | Return the current user list | None |
| `POST` | `/login` | Authenticate a user and return their token | None |
| `GET` | `/test_token` | Verify the supplied token | Token |

### Register

```bash
curl -X POST http://127.0.0.1:8000/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "ada",
    "email": "ada@example.com",
    "password": "a-secure-password",
    "confirm_password": "a-secure-password"
  }'
```

Successful responses include the created user's public details and a token:

```json
{
  "success": true,
  "user": {
    "id": 1,
    "username": "ada",
    "email": "ada@example.com"
  },
  "token": "your-token"
}
```

### Login

```bash
curl -X POST http://127.0.0.1:8000/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "ada",
    "password": "a-secure-password"
  }'
```

### Verify a token

Send the token using the `Authorization` header:

```bash
curl http://127.0.0.1:8000/test_token \
  -H "Authorization: Token your-token"
```

## Project structure

```text
.
├── api/
│   ├── serializers.py   # Request validation and response serialization
│   ├── settings.py      # Django and DRF configuration
│   ├── urls.py          # API routes
│   └── views.py         # Registration, login, and token verification
├── manage.py
├── requirements.txt
└── db.sqlite3
```

## Development note

This is a local development and learning project. Before deploying it, move
secrets and debug settings into environment variables, configure production
security settings, and review whether the public user-listing endpoint should
remain enabled.
