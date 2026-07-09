import uuid
from datetime import datetime, timezone

from storage import read_tasks, write_tasks


class TaskError(Exception):
    pass


class TaskNotFoundError(TaskError):
    pass


class ValidationError(TaskError):
    pass


def _now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def list_tasks(completada=None):
    tasks = read_tasks()
    if completada is not None:
        tasks = [t for t in tasks if t["completada"] == completada]
    return tasks


def get_task(task_id):
    tasks = read_tasks()
    for t in tasks:
        if t["id"] == task_id:
            return t
    raise TaskNotFoundError(f"Tarea con id '{task_id}' no encontrada")


def create_task(titulo, descripcion=""):
    if not titulo or not titulo.strip():
        raise ValidationError("El título es obligatorio y no puede estar vacío")
    task = {
        "id": str(uuid.uuid4()),
        "titulo": titulo.strip(),
        "descripcion": descripcion.strip() if descripcion else "",
        "completada": False,
        "fecha_creacion": _now(),
    }
    tasks = read_tasks()
    tasks.append(task)
    write_tasks(tasks)
    return task


def update_task(task_id, titulo=None, descripcion=None, completada=None):
    tasks = read_tasks()
    for t in tasks:
        if t["id"] == task_id:
            if titulo is not None:
                if not titulo.strip():
                    raise ValidationError("El título no puede estar vacío")
                t["titulo"] = titulo.strip()
            if descripcion is not None:
                t["descripcion"] = descripcion.strip()
            if completada is not None:
                t["completada"] = bool(completada)
            write_tasks(tasks)
            return t
    raise TaskNotFoundError(f"Tarea con id '{task_id}' no encontrada")


def delete_task(task_id):
    tasks = read_tasks()
    filtered = [t for t in tasks if t["id"] != task_id]
    if len(filtered) == len(tasks):
        raise TaskNotFoundError(f"Tarea con id '{task_id}' no encontrada")
    write_tasks(filtered)