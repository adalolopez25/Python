from fastapi import FastAPI, Query
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="API de Productos")

# Modelos
class Producto(BaseModel):
    id: int
    nombre: str
    precio: float
    categoria: str
    stock: int

class ProductoCreate(BaseModel):
    nombre: str
    precio: float
    categoria: str
    stock: int

# Datos de ejemplo
productos = [
    Producto(id=1, nombre="Laptop", precio=1000.0, categoria="Tecnología", stock=5),
    Producto(id=2, nombre="Mouse", precio=25.5, categoria="Tecnología", stock=10),
    Producto(id=3, nombre="Silla", precio=150.0, categoria="Oficina", stock=3),
    Producto(id=4, nombre="Monitor", precio=300.0, categoria="Tecnología", stock=7),
]

contador_id = 5

# ENDPOINTS
@app.get("/")
def inicio():
    return {
        "api": "Productos",
        "endpoints": [
            "GET /productos",
            "GET /productos/{id}",
            "POST /productos",
            "GET /productos/buscar/?categoria=tecnologia"
        ]
    }

@app.get("/productos", response_model=List[Producto])
def obtener_productos():
    """Obtener todos los productos"""
    return productos

@app.get("/productos/{producto_id}", response_model=Producto)
def obtener_producto(producto_id: int):
    """Obtener un producto por ID"""
    for producto in productos:
        if producto.id == producto_id:
            return producto
    raise HTTPException(status_code=404, detail="Producto no encontrado")

@app.get("/productos/buscar/")
def buscar_productos(
    categoria: Optional[str] = Query(None, description="Filtrar por categoría"),
    precio_max: Optional[float] = Query(None, description="Precio máximo"),
    nombre: Optional[str] = Query(None, description="Buscar en nombre")
):
    """Buscar productos con filtros"""
    resultados = productos

    if categoria:
        resultados = [p for p in resultados if p.categoria.lower() == categoria.lower()]

    if precio_max:
        resultados = [p for p in resultados if p.precio <= precio_max]

    if nombre:
        resultados = [p for p in resultados if nombre.lower() in p.nombre.lower()]

    return {
        "filtros": {
            "categoria": categoria,
            "precio_max": precio_max,
            "nombre": nombre
        },
        "resultados": resultados,
        "total": len(resultados)
    }

@app.post("/productos", response_model=Producto)
def crear_producto(producto: ProductoCreate):
    """Crear un nuevo producto"""
    global contador_id

    nuevo_producto = Producto(
        id=contador_id,
        nombre=producto.nombre,
        precio=producto.precio,
        categoria=producto.categoria,
        stock=producto.stock
    )

    productos.append(nuevo_producto)
    contador_id += 1

    return nuevo_producto

@app.get("/stats")
def estadisticas():
    """Estadísticas de productos"""
    total_productos = len(productos)
    total_stock = sum(p.stock for p in productos)
    valor_inventario = sum(p.precio * p.stock for p in productos)

    return {
        "total_productos": total_productos,
        "total_stock": total_stock,
        "valor_inventario": round(valor_inventario, 2),
        "productos_por_categoria": {
            cat: len([p for p in productos if p.categoria == cat])
            for cat in set(p.categoria for p in productos)
        }
    }

