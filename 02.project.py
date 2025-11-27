"""
Sistema de inventarios
"""

"""
Sistema de gestión de inventario para una tienda
"""
import json

class Inventario:
    def __init__(self):
        self.productos = {}
        self.cargar_inventario()

    def cargar_inventario(self):
        try:
            with open('inventario.json', 'r') as f:
                self.productos = json.load(f)
        except FileNotFoundError:
            self.productos = {}

    def guardar_inventario(self):
        with open('inventario.json', 'w') as f:
            json.dump(self.productos, f, indent=2)

    def agregar_producto(self):
        id_producto = input("ID del producto: ")
        if id_producto in self.productos:
            print("❌ El producto ya existe")
            return

        nombre = input("Nombre: ")
        try:
            precio = float(input("Precio: "))
            stock = int(input("Stock inicial: "))
        except ValueError:
            print("❌ Precio y stock deben ser números")
            return

        self.productos[id_producto] = {
            "nombre": nombre,
            "precio": precio,
            "stock": stock
        }
        self.guardar_inventario()
        print(f"✅ Producto '{nombre}' agregado!")

    def buscar_producto(self):
        id_producto = input("ID del producto a buscar: ")
        producto = self.productos.get(id_producto)

        if producto:
            print(f"\n--- PRODUCTO ENCONTRADO ---")
            print(f"ID: {id_producto}")
            print(f"Nombre: {producto['nombre']}")
            print(f"Precio: ${producto['precio']:.2f}")
            print(f"Stock: {producto['stock']} unidades")
        else:
            print("❌ Producto no encontrado")

    def actualizar_stock(self):
        id_producto = input("ID del producto: ")
        if id_producto not in self.productos:
            print("❌ Producto no encontrado")
            return

        try:
            nuevo_stock = int(input("Nuevo stock: "))
            self.productos[id_producto]["stock"] = nuevo_stock
            self.guardar_inventario()
            print("✅ Stock actualizado!")
        except ValueError:
            print("❌ El stock debe ser un número entero")

    def mostrar_inventario(self):
        if not self.productos:
            print("📦 El inventario está vacío")
            return

        print("\n--- INVENTARIO COMPLETO ---")
        total_valor = 0

        for id_producto, datos in self.productos.items():
            valor_producto = datos["precio"] * datos["stock"]
            total_valor += valor_producto

            print(f"ID: {id_producto}")
            print(f"  Producto: {datos['nombre']}")
            print(f"  Precio: ${datos['precio']:.2f}")
            print(f"  Stock: {datos['stock']}")
            print(f"  Valor total: ${valor_producto:.2f}")
            print("-" * 20)

        print(f"💰 VALOR TOTAL DEL INVENTARIO: ${total_valor:.2f}")

def main():
    inventario = Inventario()

    while True:
        print("\n=== SISTEMA DE INVENTARIO ===")
        print("1. Agregar producto")
        print("2. Buscar producto")
        print("3. Actualizar stock")
        print("4. Mostrar inventario completo")
        print("5. Salir")

        opcion = input("Selecciona una opción: ")

        opciones = {
            "1": inventario.agregar_producto,
            "2": inventario.buscar_producto,
            "3": inventario.actualizar_stock,
            "4": inventario.mostrar_inventario,
            "5": lambda: (print("👋 ¡Hasta luego!"), exit())
        }

        funcion = opciones.get(opcion)
        if funcion:
            funcion()
        else:
            print("❌ Opción no válida")

if __name__ == "__main__":
    main()
