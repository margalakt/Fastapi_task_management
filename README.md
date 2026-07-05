# Task Manager API (SQL)

REST API for managing users and tasks.

Built with FastAPI, SQLAlchemy, and SQLite. Covered by automated Pytest tests and supports Docker deployment.

## Technologies

- Python 3.12
- FastAPI
- SQLAlchemy
- SQLite
- Pytest
- Docker
- GitHub Actions

## Project Structure

```
├── app/
│   ├── main.py              # FastAPI application and routes
│   ├── database.py          # SQLite connection and session
│   ├── models.py            # SQLAlchemy models
│   └── crud.py              # Database operations
├── tests/
│   ├── test_users.py
│   ├── test_tasks.py
│   └── test_db.py
├── utils/
│   ├── api_client.py
│   └── db_client.py         
├── .github/
│   └── workflows/
│       └── tests.yml        # CI pipeline (Pytest on push/PR)
├── conftest.py              # Pytest fixtures
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .gitignore
└── .env.example
```

## Getting Started

```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>

pip install -r requirements.txt
uvicorn app.main:app --reload
```

API: http://localhost:8000  
Docs: http://localhost:8000/docs

## Docker

Run the application:

```bash
docker compose up --build
```

## Tests

```bash
pytest -v
```

Tests are automatically executed via GitHub Actions on every push and pull request.

## Environment Variables

Create a `.env` file from `.env.example`.

| Variable       | Description          | Default                       |
|----------------|----------------------|-------------------------------|
| `DATABASE_URL` | Database connection  | `sqlite:///./task_manager.db` |

Example:

```env
DATABASE_URL=sqlite:///./task_manager.db
```
