"""
Sistema de inventario usando SOLO fundamentos de Python
"""

# Lista global para almacenar productos
productos = []

def mostrar_menu():
    print("\n=== INVENTARIO BÁSICO ===")
    print("1. Agregar producto")
    print("2. Agregar varios productos")
    print("3. Ver todos los productos")
    print("4. Buscar producto por ID")
    print("5. Actualizar stock")
    print("6. Eliminar producto")
    print("7. Salir")

def agregar_producto():
    print("\n--- AGREGAR PRODUCTO ---")

    id_producto = input("ID del producto: ")
    nombre = input("Nombre: ")

    # Validar que el precio sea número
    try:
        precio = float(input("Precio: "))
        stock = int(input("Stock: "))
    except ValueError:
        print("❌ Error: El precio debe ser un número y el stock un entero")
        return

    # Crear diccionario del producto
    nuevo_producto = {
        'id': id_producto,
        'nombre': nombre,
        'precio': precio,
        'stock': stock
    }

    # Agregar a la lista
    productos.append(nuevo_producto)
    print(f"✅ Producto '{nombre}' agregado correctamente")

def ver_productos():
    print("\n--- LISTA DE PRODUCTOS ---")

    if len(productos) == 0:
        print("📦 El inventario está vacío")
        return

    for producto in productos:
        print(f"ID: {producto['id']}")
        print(f"  Nombre: {producto['nombre']}")
        print(f"  Precio: ${producto['precio']:.2f}")
        print(f"  Stock: {producto['stock']}")
        print("-" * 20)

def buscar_producto():
    print("\n--- BUSCAR PRODUCTO ---")
    id_buscar = input("ID del producto a buscar: ")

    encontrado = False
    for producto in productos:
        if producto['id'] == id_buscar:
            print(f"\n✅ Producto encontrado:")
            print(f"ID: {producto['id']}")
            print(f"Nombre: {producto['nombre']}")
            print(f"Precio: ${producto['precio']:.2f}")
            print(f"Stock: {producto['stock']}")
            encontrado = True
            break

    if not encontrado:
        print("❌ Producto no encontrado")

def actualizar_stock():
    print("\n--- ACTUALIZAR STOCK ---")
    id_actualizar = input("ID del producto: ")

    for producto in productos:
        if producto['id'] == id_actualizar:
            try:
                nuevo_stock = int(input("Nuevo stock: "))
                producto['stock'] = nuevo_stock
                print("✅ Stock actualizado correctamente")
            except ValueError:
                print("❌ Error: El stock debe ser un número entero")
            return

    print("❌ Producto no encontrado")

def eliminar_producto():
    print("\n--- ELIMINAR PRODUCTO ---")
    id_eliminar = input("ID del producto a eliminar: ")

    for i in range(len(productos)):
        if productos[i]['id'] == id_eliminar:
            nombre_eliminado = productos[i]['nombre']
            productos.pop(i)  # Eliminar de la lista
            print(f"✅ Producto '{nombre_eliminado}' eliminado correctamente")
            return

    print("❌ Producto no encontrado")

def calcular_valor_total():
    """Función extra: calcular valor total del inventario"""
    total = 0
    for producto in productos:
        total += producto['precio'] * producto['stock']
    return total

# PROGRAMA PRINCIPAL
def main():
    print("🎉 BIENVENIDO AL SISTEMA DE INVENTARIO")

    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-6): ")

        if opcion == "1":
            agregar_producto()
        elif opcion == "2":
            agregar_varios_productos()
        elif opcion == "3":
            ver_productos()
        elif opcion == "4":
            buscar_producto()
        elif opcion == "5":
            actualizar_stock()
        elif opcion == "6":
            eliminar_producto()
        elif opcion == "7":
            print("👋 ¡Gracias por usar el sistema! ¡Hasta luego!")
            break
        else:
            print("❌ Opción no válida. Por favor elige 1-7")

# Punto de entrada
if __name__ == "__main__":
    main()
