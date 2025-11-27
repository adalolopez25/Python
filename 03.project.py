"""
API REST simple con FastAPI para gestión de usuarios
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

# Instancia de FastAPI
app = FastAPI(title="API de Usuarios", version="1.0.0")

# Modelo de datos con Pydantic
class Usuario(BaseModel):
    id: int
    nombre: str
    email: str
    edad: Optional[int] = None
    activo: bool = True

class UsuarioCreate(BaseModel):
    nombre: str
    email: str
    edad: Optional[int] = None

# Base de datos en memoria
base_datos = []
contador_id = 1

# Endpoints de la API
@app.get("/")
def read_root():
    return {"mensaje": "¡Bienvenido a la API de Usuarios!", "version": "1.0.0"}

@app.get("/usuarios", response_model=List[Usuario])
def obtener_usuarios(activo: bool = None):
    """
    Obtener todos los usuarios, opcionalmente filtrar por estado activo
    """
    if activo is None:
        return base_datos

    return [usuario for usuario in base_datos if usuario.activo == activo]

@app.get("/usuarios/{usuario_id}", response_model=Usuario)
def obtener_usuario(usuario_id: int):
    """
    Obtener un usuario específico por ID
    """
    usuario = next((u for u in base_datos if u.id == usuario_id), None)
    if usuario is None:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario

@app.post("/usuarios", response_model=Usuario)
def crear_usuario(usuario: UsuarioCreate):
    """
    Crear un nuevo usuario
    """
    global contador_id

    nuevo_usuario = Usuario(
        id=contador_id,
        nombre=usuario.nombre,
        email=usuario.email,
        edad=usuario.edad
    )

    base_datos.append(nuevo_usuario)
    contador_id += 1

    return nuevo_usuario

@app.put("/usuarios/{usuario_id}", response_model=Usuario)
def actualizar_usuario(usuario_id: int, usuario_actualizado: UsuarioCreate):
    """
    Actualizar un usuario existente
    """
    usuario_existente = next((u for u in base_datos if u.id == usuario_id), None)
    if usuario_existente is None:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    usuario_existente.nombre = usuario_actualizado.nombre
    usuario_existente.email = usuario_actualizado.email
    usuario_existente.edad = usuario_actualizado.edad

    return usuario_existente

@app.delete("/usuarios/{usuario_id}")
def eliminar_usuario(usuario_id: int):
    """
    Eliminar un usuario (cambiar estado a inactivo)
    """
    usuario = next((u for u in base_datos if u.id == usuario_id), None)
    if usuario is None:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    usuario.activo = False
    return {"mensaje": f"Usuario {usuario_id} desactivado correctamente"}

# Para ejecutar: uvicorn nombre_archivo:app --reload
