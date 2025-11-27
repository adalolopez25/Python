from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel
from typing import List, Optional
import secrets

app = FastAPI(title="API de Usuarios")

# Modelos
class Usuario(BaseModel):
    id: int
    username: str
    email: str
    activo: bool = True

class UsuarioCreate(BaseModel):
    username: str
    email: str
    password: str

class LoginRequest(BaseModel):
    username: str
    password: str

# "Base de datos"
usuarios = []
tokens = {}  # token -> user_id
contador_id = 1

# Usuario de ejemplo
usuarios.append(Usuario(id=1, username="admin", email="admin@ejemplo.com"))

# ENDPOINTS PÚBLICOS
@app.post("/registro", response_model=Usuario)
def registrar_usuario(usuario: UsuarioCreate):
    """Registrar nuevo usuario"""
    global contador_id

    # Verificar si el usuario ya existe
    for u in usuarios:
        if u.username == usuario.username or u.email == usuario.email:
            raise HTTPException(status_code=400, detail="Usuario o email ya existen")

    nuevo_usuario = Usuario(
        id=contador_id,
        username=usuario.username,
        email=usuario.email
    )

    usuarios.append(nuevo_usuario)
    contador_id += 1

    return nuevo_usuario

@app.post("/login")
def login(credenciales: LoginRequest):
    """Iniciar sesión (autenticación simple)"""
    # En un caso real, verificarías la contraseña hasheada
    for usuario in usuarios:
        if usuario.username == credenciales.username:
            # Generar token
            token = secrets.token_hex(16)
            tokens[token] = usuario.id
            return {
                "mensaje": "Login exitoso",
                "token": token,
                "usuario": {
                    "id": usuario.id,
                    "username": usuario.username,
                    "email": usuario.email
                }
            }

    raise HTTPException(status_code=401, detail="Credenciales incorrectas")

# Función para verificar token
def verificar_token(token: str = Header(...)):
    if token not in tokens:
        raise HTTPException(status_code=401, detail="Token inválido")
    return tokens[token]

# ENDPOINTS PROTEGIDOS
@app.get("/perfil")
def obtener_perfil(user_id: int = Header(...)):
    """Obtener perfil del usuario actual (protegido)"""
    for usuario in usuarios:
        if usuario.id == user_id:
            return usuario

    raise HTTPException(status_code=404, detail="Usuario no encontrado")

@app.get("/usuarios", response_model=List[Usuario])
def obtener_usuarios():
    """Obtener todos los usuarios"""
    return usuarios

@app.put("/usuarios/{usuario_id}")
def actualizar_usuario(usuario_id: int, usuario_actualizado: UsuarioCreate, user_id: int = Header(...)):
    """Actualizar usuario (solo propio)"""
    if usuario_id != user_id:
        raise HTTPException(status_code=403, detail="No puedes actualizar otros usuarios")

    for usuario in usuarios:
        if usuario.id == usuario_id:
            usuario.username = usuario_actualizado.username
            usuario.email = usuario_actualizado.email
            return {"mensaje": "Usuario actualizado", "usuario": usuario}

    raise HTTPException(status_code=404, detail="Usuario no encontrado")

@app.post("/logout")
def logout(token: str = Header(...)):
    """Cerrar sesión"""
    if token in tokens:
        del tokens[token]
    return {"mensaje": "Logout exitoso"}

# Endpoint público para ver información general
@app.get("/")
def inicio():
    return {
        "api": "Sistema de Usuarios",
        "total_usuarios": len(usuarios),
        "endpoints_publicos": ["POST /registro", "POST /login"],
        "endpoints_protegidos": ["GET /perfil", "GET /usuarios", "PUT /usuarios/{id}", "POST /logout"]
    }
