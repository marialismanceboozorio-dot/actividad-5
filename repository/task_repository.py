class TaskRepository:
    def __init__(self):
        self.tasks = [ ] 
    
    def add(self, task):

        task.id = len(self.tasks) + 1
        
        self.tasks.append(task)

    def get_all(self):
        return self.tasks
    