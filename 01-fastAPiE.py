from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="API de Tareas", version="1.0.0")

# Modelo de datos
class Tarea(BaseModel):
    id: int
    titulo: str
    descripcion: Optional[str] = None
    completada: bool = False

class TareaCreate(BaseModel):
    titulo: str
    descripcion: Optional[str] = None

# "Base de datos" en memoria
tareas = []
contador_id = 1

# ENDPOINTS
@app.get("/")
def inicio():
    return {"mensaje": "¡Bienvenido a la API de Tareas!"}

@app.get("/tareas", response_model=List[Tarea])
def obtener_tareas():
    """Obtener todas las tareas"""
    return tareas

@app.get("/tareas/{tarea_id}", response_model=Tarea)
def obtener_tarea(tarea_id: int):
    """Obtener una tarea por ID"""
    for tarea in tareas:
        if tarea.id == tarea_id:
            return tarea
    raise HTTPException(status_code=404, detail="Tarea no encontrada")

@app.post("/tareas", response_model=Tarea)
def crear_tarea(tarea: TareaCreate):
    """Crear una nueva tarea"""
    global contador_id

    nueva_tarea = Tarea(
        id=contador_id,
        titulo=tarea.titulo,
        descripcion=tarea.descripcion
    )

    tareas.append(nueva_tarea)
    contador_id += 1

    return nueva_tarea

@app.put("/tareas/{tarea_id}", response_model=Tarea)
def actualizar_tarea(tarea_id: int, tarea_actualizada: TareaCreate):
    """Actualizar una tarea existente"""
    for tarea in tareas:
        if tarea.id == tarea_id:
            tarea.titulo = tarea_actualizada.titulo
            tarea.descripcion = tarea_actualizada.descripcion
            return tarea

    raise HTTPException(status_code=404, detail="Tarea no encontrada")

@app.delete("/tareas/{tarea_id}")
def eliminar_tarea(tarea_id: int):
    """Eliminar una tarea"""
    for i, tarea in enumerate(tareas):
        if tarea.id == tarea_id:
            tareas.pop(i)
            return {"mensaje": f"Tarea {tarea_id} eliminada"}

    raise HTTPException(status_code=404, detail="Tarea no encontrada")

# Ejecutar: uvicorn nombre_archivo:app --reload
