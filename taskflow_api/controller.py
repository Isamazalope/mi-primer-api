from fastapi import APIRouter, HTTPException
from .service import TaskService
from .models import Task

# Creamos un router en lugar de "app = FastAPI()"
router = APIRouter()
service = TaskService()

# --- BACKLOG ---
@router.post("/backlog/tasks", status_code=201)
def create_task(data: dict):
    if "title" not in data: 
        raise HTTPException(400, "El título es obligatorio")
    return service.create_task(data["title"])

@router.get("/backlog/tasks")
def list_tasks():
    return service.get_backlog()

@router.delete("/backlog/tasks/{id}", status_code=204)
def delete_task(id: str):
    if not service.remove_task(id):
        raise HTTPException(404, "Tarea no encontrada")
    return

# --- UNDO (PILA) ---
@router.get("/undo/peek")
def peek_undo():
    action = service.get_last_action()
    if not action: raise HTTPException(404, "No hay acciones en la pila")
    return action

@router.delete("/undo", status_code=204)
def pop_undo():
    if not service.undo_action():
        raise HTTPException(404, "Nada que deshacer")

# --- QUEUE (COLA) ---
@router.post("/queue")
def enqueue(data: dict):
    task = service.send_to_queue(data.get("taskId"))
    if not task: raise HTTPException(404, "Tarea no encontrada en el backlog")
    return {"message": "Tarea encolada con éxito", "task": task}

@router.get("/queue/next")
def next_in_queue():
    task = service.see_next_in_queue()
    if not task: raise HTTPException(404, "La cola de procesamiento está vacía")
    return task

@router.delete("/queue")
def dequeue():
    task = service.process_next()
    if not task: raise HTTPException(404, "No hay tareas para procesar")
    return {"status": "procesado", "task": task}