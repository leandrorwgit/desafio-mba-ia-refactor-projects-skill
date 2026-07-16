class TaskController:
    def __init__(self, task_model):
        self.task_model = task_model

    def list_tasks(self):
        return self.task_model.list_all()

    def create_task(self, payload):
        title = str(payload.get("title", "")).strip()
        owner = str(payload.get("owner", "")).strip()
        if not title or not owner:
            raise ValueError("title e owner são obrigatórios")
        return self.task_model.create(title, owner)

    def complete_task(self, task_id):
        task = self.task_model.mark_done(int(task_id))
        if not task:
            raise LookupError("Task não encontrada")
        return task
