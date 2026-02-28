#  TaskFlow API - Gestión de Tareas con Estructuras de Datos

TaskFlow es una API REST desarrollada con **Python** y **FastAPI** que implementa estructuras de datos clásicas en memoria para gestionar un flujo de trabajo de tareas. El proyecto aplica una **arquitectura por capas** para separar las responsabilidades de forma limpia.

##  Stack Tecnológico
* **Lenguaje:** Python 3.10+
* **Framework:** FastAPI
* **Servidor ASGI:** Uvicorn

##  Arquitectura del Proyecto
El sistema está dividido en 4 capas siguiendo las mejores prácticas:
1. **Model:** Define la entidad `Task` y el objeto `Action`.
2. **Repository:** Donde residen las estructuras de datos (**Lista Enlazada**, **Pila** y **Cola**) y la lógica de manipulación de punteros.
3. **Service:** Orquestador de la lógica de negocio (ej. registrar un "Undo" automáticamente al crear tareas).
4. **Controller:** Define los endpoints, maneja las peticiones HTTP y devuelve los códigos de estado (201, 200, 204, 404).

##  Estructuras Implementadas
* **Lista Enlazada (Backlog):** Almacena las tareas de forma dinámica.
* **Pila/Stack (Undo):** Registra las acciones realizadas para visualizarlas o eliminarlas (LIFO).
* **Cola/Queue (Processing):** Gestiona el orden de procesamiento de tareas (FIFO).

##  Instrucciones de Ejecución

1. **Instalar dependencias:**
   ```bash
   pip install fastapi uvicorn
