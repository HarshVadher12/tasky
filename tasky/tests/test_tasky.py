import unittest

import tasky


class TaskyTests(unittest.TestCase):
    def test_add_task_assigns_ids(self):
        tasks = []
        tasky.add_task(tasks, "first")
        second = tasky.add_task(tasks, "second")
        self.assertEqual(second["id"], 2)
        self.assertFalse(second["done"])

    def test_complete_task_marks_done(self):
        tasks = []
        tasky.add_task(tasks, "write tests")
        tasky.complete_task(tasks, 1)
        self.assertTrue(tasks[0]["done"])

    def test_complete_missing_task_raises(self):
        with self.assertRaises(ValueError):
            tasky.complete_task([], 99)

    def test_remove_task_deletes_it(self):
        tasks = []
        tasky.add_task(tasks, "temporary")
        tasky.remove_task(tasks, 1)
        self.assertEqual(tasks, [])

    def test_ids_stay_unique_after_remove(self):
        tasks = []
        tasky.add_task(tasks, "one")
        tasky.add_task(tasks, "two")
        tasky.remove_task(tasks, 1)
        third = tasky.add_task(tasks, "three")
        self.assertEqual(third["id"], 3)
    def test_format_shows_checkbox(self):
        tasks = [{"id": 1, "title": "ship it", "done": True}]
        self.assertEqual(tasky.format_tasks(tasks), "[x] 1. ship it")


if __name__ == "__main__":
    unittest.main()
