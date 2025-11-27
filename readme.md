## Estructura basica fastApi##

from fastapi import FastAPI

app = FastAPI()  # Crear aplicación

@app.get("/")    # Decorador para ruta GET
def read_root():
    return {"message": "Hello World"}


## Metodos http ##
@app.get("/items")        # Obtener datos
@app.post("/items")       # Crear datos
@app.put("/items/{id}")   # Actualizar datos
@app.delete("/items/{id}")# Eliminar datos

## Parametros ##
# Parámetros de ruta
@app.get("/items/{item_id}")
def get_item(item_id: int):  # Conversión automática de tipos
    return {"item_id": item_id}

# Parámetros de query
@app.get("/items/")
def read_items(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}


## Metodos de array ##
# agregar #

mi_lista.append(6)           # [1, 2, 3, 4, 5, 6] - Agrega al final
mi_lista.insert(2, 99)       # [1, 2, 99, 3, 4, 5, 6] - Inserta en posición
mi_lista.extend([7, 8, 9])   # [1, 2, 99, 3, 4, 5, 6, 7, 8, 9] - Extiende con otra lista

# Eliminar #
mi_lista.remove(99)          # [1, 2, 3, 4, 5, 6, 7, 8, 9] - Elimina por valor
elemento = mi_lista.pop()    # elemento = 9, lista = [1, 2, 3, 4, 5, 6, 7, 8]
elemento = mi_lista.pop(2)   # elemento = 3, lista = [1, 2, 4, 5, 6, 7, 8]
mi_lista.clear()             # [] - Vacía la lista completa

# Buscar y ordenar #
mi_lista = [5, 2, 8, 1, 9]
indice = mi_lista.index(8)   # 2 - Encuentra índice del valor
cantidad = mi_lista.count(2) # 1 - Cuenta ocurrencias
mi_lista.sort()              # [1, 2, 5, 8, 9] - Ordena ascendente
mi_lista.sort(reverse=True)  # [9, 8, 5, 2, 1] - Ordena descendente
mi_lista.reverse()           # Invierte el orden actual

# Copiar y obtener info #
copia = mi_lista.copy()      # Copia superficial
copia = mi_lista[:]          # Otra forma de copiar
longitud = len(mi_lista)     # Cantidad de elementos

## Metodos de diccionarios ##
mi_diccionario = {"nombre": "Ana", "edad": 25, "ciudad": "Madrid"}

# Acceder y modificar #
valor = mi_diccionario["nombre"]           # "Ana"
valor = mi_diccionario.get("edad")         # 25
valor = mi_diccionario.get("pais", "N/A")  # "N/A" (valor por defecto)

mi_diccionario["edad"] = 26                # Actualizar valor
mi_diccionario["pais"] = "España"          # Agregar nueva clave

# ELiminar elementos #
valor = mi_diccionario.pop("ciudad")       # Elimina y retorna valor
par = mi_diccionario.popitem()             # Elimina último par (clave, valor)
del mi_diccionario["edad"]                 # Elimina clave
mi_diccionario.clear()                     # Vacía el diccionario

# Obtener claves, valores y pares #
claves = mi_diccionario.keys()             # dict_keys(['nombre', 'pais'])
valores = mi_diccionario.values()          # dict_values(['Ana', 'España'])
pares = mi_diccionario.items()             # dict_items([('nombre', 'Ana'), ('pais', 'España')])

# Actualizar y mas #
mi_diccionario.update({"edad": 30, "profesion": "Ingeniera"})  # Actualiza múltiples valores
existe = "nombre" in mi_diccionario        # True - Verifica si clave existe
longitud = len(mi_diccionario)             # 3 - Cantidad de pares clave-valor


## Metodos para recorrer con for ##

# Recorrer con listas #
frutas = ["manzana", "banana", "naranja"]

for fruta in frutas:
    print(f"Me gusta la {fruta}")

# Recorrer listas con indixe #
frutas = ["manzana", "banana", "naranja"]

for indice, fruta in enumerate(frutas):
    print(f"Índice {indice}: {fruta}")

# Recorrer diccionarios (clave) #
persona = {"nombre": "Carlos", "edad": 30, "ciudad": "Barcelona"}

for clave in persona:
    print(f"Clave: {clave}")

# Recorrer Diccionarios (valores) #
for valor in persona.values():
    print(f"Valor: {valor}")

# Recorrer diccionarios (clave y valor) #
for clave, valor in persona.items():
    print(f"{clave}: {valor}")

# Recorrer con range #
for i in range(5):
    print(f"Número: {i}")

# Recorrer con range custom #
for i in range(2, 10, 2):  # inicio=2, fin=10, paso=2
    print(f"Número par: {i}")

# Recorrer multiples listas #
nombres = ["Ana", "Luis", "Marta"]
edades = [25, 30, 28]

for nombre, edad in zip(nombres, edades):
    print(f"{nombre} tiene {edad} años")

# Recorrer texto #
texto = "Hola"

for letra in texto:
    print(letra)

# Ejemplo 1: Procesar Lista de Productos #
productos = [
    {"id": 1, "nombre": "Laptop", "precio": 1000},
    {"id": 2, "nombre": "Mouse", "precio": 25},
    {"id": 3, "nombre": "Teclado", "precio": 75}
]

# Recorrer y mostrar productos
for producto in productos:
    print(f"Producto {producto['id']}: {producto['nombre']} - ${producto['precio']}")

# Calcular precio total
total = 0
for producto in productos:
    total += producto["precio"]

print(f"Precio total: ${total}")

# Ejemplo 2: Filtrar y Transformar #
# Filtrar productos caros (> $50)
productos_caros = []
for producto in productos:
    if producto["precio"] > 50:
        productos_caros.append(producto)

# Crear lista solo de nombres
nombres = [producto["nombre"] for producto in productos]  # List comprehension



## Chear sheet ##

Listas:

    append(), insert(), extend()

    remove(), pop(), clear()

    index(), count(), sort(), reverse()

    copy(), len()

Diccionarios:

    get(), keys(), values(), items()

    update(), pop(), popitem(), clear()

    in operator, len()

For Loops:

    for elemento in lista

    for indice, elemento in enumerate(lista)

    for clave in diccionario

    for clave, valor in diccionario.items()

    for i in range()

    for a, b in zip(lista1, lista2)
