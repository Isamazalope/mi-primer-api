from fastapi import FastAPI
from .controller import router  # Importamos el router que creamos arriba

app = FastAPI(title="TaskFlow API - Estructuras de Datos")

# Incluimos las rutas del controlador
app.include_router(router)

@app.get("/")
def read_root():
    return {"message": "Bienvenido a TaskFlow API. Ve a /docs para probar los endpoints."}