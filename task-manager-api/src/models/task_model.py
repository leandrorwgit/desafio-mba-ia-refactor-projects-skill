from itertools import count

class TaskModel:
    def __init__(self):
        self._ids = count(1)
        self._tasks = {}

    def list_all(self):
        return list(self._tasks.values())

    def create(self, title, owner):
        task_id = next(self._ids)
        task = {"id": task_id, "title": title, "owner": owner, "done": False}
        self._tasks[task_id] = task
        return task

    def mark_done(self, task_id):
        task = self._tasks.get(task_id)
        if not task:
            return None
        task["done"] = True
        return task
