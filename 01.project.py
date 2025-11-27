"""
Gestor de Tareas
"""

"""
Sistema simple de gestión de tareas
"""
# Lista global de tareas
tareas = []

def mostrar_menu():
    print("\n=== GESTOR DE TAREAS ===")
    print("1. Agregar tarea")
    print("2. Ver tareas")
    print("3. Marcar tarea como completada")
    print("4. Eliminar tarea")
    print("5. Salir")

def agregar_tarea():
    nombre = input("Nombre de la tarea: ")
    tarea = {
        "id": len(tareas) + 1,
        "nombre": nombre,
        "completada": False
    }
    tareas.append(tarea)
    print(f"✅ Tarea '{nombre}' agregada!")

def ver_tareas():
    if not tareas:
        print("📝 No hay tareas pendientes")
        return

    print("\n--- LISTA DE TAREAS ---")
    for tarea in tareas:
        estado = "✅" if tarea["completada"] else "⏳"
        print(f"{tarea['id']}. {tarea['nombre']} {estado}")

def completar_tarea():
    ver_tareas()
    try:
        id_tarea = int(input("ID de tarea a completar: "))
        for tarea in tareas:
            if tarea["id"] == id_tarea:
                tarea["completada"] = True
                print(f"🎉 Tarea '{tarea['nombre']}' completada!")
                return
        print("❌ ID no encontrado")
    except ValueError:
        print("❌ Ingresa un número válido")

def eliminar_tarea():
    ver_tareas()
    try:
        id_tarea = int(input("ID de tarea a eliminar: "))
        for i, tarea in enumerate(tareas):
            if tarea["id"] == id_tarea:
                tarea_eliminada = tareas.pop(i)
                print(f"🗑️ Tarea '{tarea_eliminada['nombre']}' eliminada!")
                return
        print("❌ ID no encontrado")
    except ValueError:
        print("❌ Ingresa un número válido")

def main():
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            agregar_tarea()
        elif opcion == "2":
            ver_tareas()
        elif opcion == "3":
            completar_tarea()
        elif opcion == "4":
            eliminar_tarea()
        elif opcion == "5":
            print("👋 ¡Hasta luego!")
            break
        else:
            print("❌ Opción no válida")

# Ejecutar el programa
if __name__ == "__main__":
    main()
