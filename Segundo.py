tareas = []

def mostrar_menu():
    print("\n--- Gestor de Tareas ---")
    print("1. Agregar tarea")
    print("2. Ver tarea")
    print("3. Salir")

def agregar_tarea():
    tarea = input("Escribe la tarea: ")
    tareas.append(tarea)
    print(f"Tarea '{tarea}' agregada.")

def ver_tareas():
    if len(tareas) == 0:
        print("No hay tareas.")
    else:
        print("\nTus Tareas:")
        for i, tarea in enumerate(tareas):
            print(f"{i + 1}. {tarea}")

def main():
    while True:
        mostrar_menu()
        opcion = input("Eligue una opcion: ")

        if opcion == "1":
            agregar_tarea()
        elif opcion == "2":
            ver_tareas()
        elif opcion == "3":
            print("Adios")
            break
        else:
            print("Opcion no valida")
main()