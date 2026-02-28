from .repository import TaskRepository
from .models import Task, Action

class TaskService:
    def __init__(self):
        self.repo = TaskRepository()

    # Backlog
    def create_task(self, title: str):
        task = Task(title=title)
        self.repo.add_to_backlog(task)
        self.repo.push_undo(Action(description=f"Tarea creada: {task.title}"))
        return task

    def get_backlog(self):
        return self.repo.get_all_backlog()

    def remove_task(self, task_id: str):
        success = self.repo.delete_from_backlog(task_id)
        if success:
            self.repo.push_undo(Action(description=f"Tarea eliminada ID: {task_id}"))
        return success

    # Undo
    def get_last_action(self):
        return self.repo.peek_undo()

    def undo_action(self):
        return self.repo.pop_undo()

    # Queue
    def send_to_queue(self, task_id: str):
        # Buscamos la tarea en el backlog para meterla a la cola
        tasks = self.repo.get_all_backlog()
        task = next((t for t in tasks if t.id == task_id), None)
        if task:
            self.repo.enqueue_task(task)
            return task
        return None

    def process_next(self):
        return self.repo.dequeue_task()

    def see_next_in_queue(self):
        return self.repo.peek_queue()