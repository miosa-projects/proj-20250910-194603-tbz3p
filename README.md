# Flask Task Manager

A minimal RESTful API for managing tasks, built with Flask and PostgreSQL.

## Features
- Create, list, update, delete tasks
- Filter tasks by completion status
- Dockerized for easy deployment
- Unit tests with pytest

## Quick Start (Local)

1. Clone repo
2. Install Python 3.11+
3. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start PostgreSQL and create database `taskdb` (or set `DATABASE_URL`)
6. Run migrations (automatic on first start):
   ```bash
   python app.py
   ```
7. Visit http://localhost:5000/health

## Run with Docker

```bash
docker build -t task-manager .
docker run -p 5000:5000 \
  -e DATABASE_URL=postgresql://user:pass@host:5432/taskdb \
  task-manager
```

## API Endpoints

| Method | Endpoint           | Description           |
|--------|--------------------|-----------------------|
| GET    | /api/tasks         | List tasks            |
| POST   | /api/tasks         | Create task           |
| GET    | /api/tasks/:id     | Get single task       |
| PUT    | /api/tasks/:id     | Update task           |
| DELETE | /api/tasks/:id     | Delete task           |

## Tests

```bash
pytest -q
```

## License

MIT