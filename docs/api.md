# pelocal_project API Documentation (Django + DRF)

Base URL: `http://127.0.0.1:8000`

## Task object

Fields:
- `id` (integer)
- `title` (string, required)
- `description` (string, optional)
- `due_date` (string, optional, format: `YYYY-MM-DD`)
- `status` (string, required, one of: `pending`, `in_progress`, `done`)

## Endpoints

### List tasks

`GET /api/tasks/`

Response: `200 OK`
- Body: `[]` or an array of Task objects

### Create task

`POST /api/tasks/`

Request JSON:
```json
{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "due_date": "2025-12-31",
  "status": "pending"
}
```

Response: `201 Created`
- Body: Task object

### Get task by id

`GET /api/tasks/{task_id}/`

Response:
- `200 OK` with Task object
- `404 Not Found` if the task does not exist

### Update task

`PUT /api/tasks/{task_id}/`

Request JSON (partial updates allowed):
```json
{ "status": "done" }
```

Response:
- `200 OK` with updated Task object
- `404 Not Found` if the task does not exist

### Delete task

`DELETE /api/tasks/{task_id}/`

Response:
- `204 No Content` if deleted
- `404 Not Found` if the task does not exist
