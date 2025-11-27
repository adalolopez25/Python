def agregar_varios_productos():
    print("\n--- AGREGAR MÚLTIPLES PRODUCTOS ---")

    try:
        cantidad = int(input("¿Cuántos productos quieres registrar? "))
        if cantidad <= 0:
            print("❌ La cantidad debe ser mayor a 0")
            return
    except ValueError:
        print("❌ Error: Debes ingresar un número entero")
        return

    productos_agregados = 0

    for i in range(cantidad):
        print(f"\n--- Producto {i + 1} de {cantidad} ---")

        id_producto = input("ID del producto: ")

        # Verificar si el ID ya existe
        id_existe = False
        for producto in productos:
            if producto['id'] == id_producto:
                print("❌ Este ID ya existe. Usa un ID diferente.")
                id_existe = True
                break

        if id_existe:
            continue  # Saltar al siguiente producto

        nombre = input("Nombre: ")

        try:
            precio = float(input("Precio: $"))
            stock = int(input("Stock: "))

            if precio < 0 or stock < 0:
                print("❌ El precio y stock no pueden ser negativos")
                continue

        except ValueError:
            print("❌ Error: El precio debe ser un número y el stock un entero")
            continue

        # Agregar producto
        nuevo_producto = {
            'id': id_producto,
            'nombre': nombre,
            'precio': precio,
            'stock': stock
        }

        productos.append(nuevo_producto)
        productos_agregados += 1
        print(f"✅ Producto '{nombre}' agregado correctamente")

    print(f"\n🎉 Se agregaron {productos_agregados} de {cantidad} productos exitosamente")
