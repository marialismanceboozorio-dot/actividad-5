from models.task import Task

class TaskService:
    def _init_(self, repository):
        self.repository = repository

    def get_tasks(self):
        return self.repository.get_all()

    def create_task(self, titulo, descripcion):
        task = Task(None, titulo, descripcion)
        self.repository.add(task)