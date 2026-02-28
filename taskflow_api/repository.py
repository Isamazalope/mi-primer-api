from collections import deque # Usaremos deque para la Cola por eficiencia O(1)

# Nodo para la Lista Enlazada
class Node:
    def __init__(self, task):
        self.task = task
        self.next = None

class TaskRepository:
    def __init__(self):
        # 1. Lista Enlazada (Backlog)
        self.head = None
        
        # 2. Pila (Undo) - Usamos una lista simple de Python como Stack
        self._undo_stack = []
        
        # 3. Cola (Processing) - Usamos deque para eficiencia
        self._processing_queue = deque()

    # --- Lógica de Lista Enlazada (Backlog) ---
    def add_to_backlog(self, task):
        new_node = Node(task)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        return task

    def get_all_backlog(self):
        tasks = []
        current = self.head
        while current:
            tasks.append(current.task)
            current = current.next
        return tasks

    def delete_from_backlog(self, task_id):
        current = self.head
        prev = None
        while current:
            if current.task.id == task_id:
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next
                return True
            prev = current
            current = current.next
        return False

    # --- Lógica de Pila (Undo) ---
    def push_undo(self, action):
        self._undo_stack.append(action)

    def pop_undo(self):
        return self._undo_stack.pop() if self._undo_stack else None

    def peek_undo(self):
        return self._undo_stack[-1] if self._undo_stack else None

    # --- Lógica de Cola (Queue) ---
    def enqueue_task(self, task):
        self._processing_queue.append(task)

    def dequeue_task(self):
        return self._processing_queue.popleft() if self._processing_queue else None

    def peek_queue(self):
        return self._processing_queue[0] if self._processing_queue else None