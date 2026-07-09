import os
import shutil
import unittest
import tempfile
import json
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import storage
from todo import (
    create_task,
    get_task,
    list_tasks,
    update_task,
    delete_task,
    TaskNotFoundError,
    ValidationError,
)


class TestTodo(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.mkdtemp()
        self.tasks_file = os.path.join(self.tmpdir, "tasks.json")
        with open(self.tasks_file, "w", encoding="utf-8") as f:
            json.dump([], f)
        storage.TASKS_FILE = self.tasks_file

    def tearDown(self):
        shutil.rmtree(self.tmpdir)

    def test_create_task(self):
        task = create_task("Comprar leche", "En el supermercado")
        self.assertIn("id", task)
        self.assertEqual(task["titulo"], "Comprar leche")
        self.assertEqual(task["descripcion"], "En el supermercado")
        self.assertFalse(task["completada"])
        self.assertIn("fecha_creacion", task)

    def test_create_task_empty_title_raises(self):
        with self.assertRaises(ValidationError):
            create_task("")
        with self.assertRaises(ValidationError):
            create_task("   ")

    def test_list_tasks(self):
        create_task("Tarea 1")
        create_task("Tarea 2")
        tasks = list_tasks()
        self.assertEqual(len(tasks), 2)

    def test_list_tasks_filter_completed(self):
        t1 = create_task("Tarea 1")
        update_task(t1["id"], completada=True)
        create_task("Tarea 2")
        completed = list_tasks(completada=True)
        pending = list_tasks(completada=False)
        self.assertEqual(len(completed), 1)
        self.assertEqual(len(pending), 1)

    def test_get_task(self):
        created = create_task("Tarea única")
        fetched = get_task(created["id"])
        self.assertEqual(fetched["id"], created["id"])

    def test_get_task_not_found(self):
        with self.assertRaises(TaskNotFoundError):
            get_task("nonexistent-id")

    def test_update_task(self):
        created = create_task("Original")
        updated = update_task(created["id"], titulo="Modificado", completada=True)
        self.assertEqual(updated["titulo"], "Modificado")
        self.assertTrue(updated["completada"])

    def test_update_task_not_found(self):
        with self.assertRaises(TaskNotFoundError):
            update_task("nonexistent-id", titulo="X")

    def test_update_task_empty_title_raises(self):
        created = create_task("Título")
        with self.assertRaises(ValidationError):
            update_task(created["id"], titulo="")

    def test_delete_task(self):
        created = create_task("A eliminar")
        delete_task(created["id"])
        with self.assertRaises(TaskNotFoundError):
            get_task(created["id"])

    def test_delete_task_not_found(self):
        with self.assertRaises(TaskNotFoundError):
            delete_task("nonexistent-id")


if __name__ == "__main__":
    unittest.main()