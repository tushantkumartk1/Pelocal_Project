# pelocal_project (Django + DRF + Templates)
A small To-Do list app built with Django and Django REST Framework.

It includes:
- REST APIs for CRUD operations on tasks
- HTML templates for listing tasks and creating new tasks
- SQLite persistence using raw SQL (no Django ORM models)
- Basic pytest coverage for API endpoints
- API documentation in `docs/api.md`

## Key constraints satisfied

- No ORM: there are no Django models. DB operations use raw SQL via `django.db.connection`.
- No generic viewset: the APIs are implemented using DRF `APIView` classes.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```


## Initialize DB (create the tasks table)

```bash
python manage.py migrate
```

This applies a migration that runs raw SQL to create the `tasks_task` table.

## Run the application

```bash
python manage.py runserver
```

Web UI:
- http://127.0.0.1:8000/

APIs:
- http://127.0.0.1:8000/api/tasks/

## Web interface behavior

- `/` shows the task dashboard
- `/tasks/new/` shows the create task form
- The UI uses JavaScript `fetch()` to call the API endpoints for create, update, and delete

## Run tests

```bash
pytest
```

## Notes

- Default database file: `db.sqlite3`
- Status values: `pending`, `in_progress`, `done`
- If you change any static files, restart the dev server.
