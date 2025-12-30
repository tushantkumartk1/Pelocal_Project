from __future__ import annotations

import logging
from datetime import date
from typing import Any, Dict, List, Optional

from django.db import connection

logger = logging.getLogger(__name__)


def _parse_due_date(value: Optional[str]) -> Optional[date]:
    if not value:
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def _row_to_task(row: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "id": int(row["id"]),
        "title": row["title"],
        "description": row.get("description"),
        "due_date": _parse_due_date(row.get("due_date")),
        "status": row["status"],
    }


def _dictfetchall(cursor) -> List[Dict[str, Any]]:
    columns = [col[0] for col in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]


def _dictfetchone(cursor) -> Optional[Dict[str, Any]]:
    columns = [col[0] for col in cursor.description]
    row = cursor.fetchone()
    if row is None:
        return None
    return dict(zip(columns, row))


def list_tasks() -> List[Dict[str, Any]]:
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT id, title, description, due_date, status FROM tasks_task ORDER BY id DESC"
        )
        rows = _dictfetchall(cursor)
    return [_row_to_task(r) for r in rows]


def get_task(task_id: int) -> Optional[Dict[str, Any]]:
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT id, title, description, due_date, status FROM tasks_task WHERE id = %s",
            [task_id],
        )
        row = _dictfetchone(cursor)
    if row is None:
        return None
    return _row_to_task(row)


def create_task(data: Dict[str, Any]) -> Dict[str, Any]:
    due_date_str = data["due_date"].isoformat() if data.get("due_date") else None

    with connection.cursor() as cursor:
        cursor.execute(
            "INSERT INTO tasks_task (title, description, due_date, status) VALUES (%s, %s, %s, %s)",
            [data["title"], data.get("description"), due_date_str, data.get("status", "pending")],
        )
        cursor.execute("SELECT last_insert_rowid()")
        new_id = int(cursor.fetchone()[0])

    task = get_task(new_id)
    if task is None:
        raise RuntimeError("Task creation failed")
    return task


def update_task(task_id: int, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    existing = get_task(task_id)
    if existing is None:
        return None

    fields = []
    params = []

    if "title" in data:
        fields.append("title = %s")
        params.append(data["title"])
    if "description" in data:
        fields.append("description = %s")
        params.append(data["description"])
    if "due_date" in data:
        fields.append("due_date = %s")
        params.append(data["due_date"].isoformat() if data["due_date"] else None)
    if "status" in data:
        fields.append("status = %s")
        params.append(data["status"])

    if not fields:
        return existing

    params.append(task_id)

    with connection.cursor() as cursor:
        cursor.execute(
            f"UPDATE tasks_task SET {', '.join(fields)} WHERE id = %s",
            params,
        )

    return get_task(task_id)


def delete_task(task_id: int) -> bool:
    with connection.cursor() as cursor:
        cursor.execute("DELETE FROM tasks_task WHERE id = %s", [task_id])
        return cursor.rowcount > 0
