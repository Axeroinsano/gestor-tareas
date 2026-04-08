import os

ARCHIVO = "tareas.txt"

tarea = []

def cargar_tareas():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r") as f:
            return [line.strip() for line in f.readlines()]
    return []

def guardar_tareas():
    with open(ARCHIVO, "w") as f:
        for tarea in tareas:
            f.write(tarea + "\n")

def mostrar_menu():
    print("\n--- Gestor de Tareas ---")
    print("1. Agregar tarea")
    print("2. Ver tarea")
    print("3. Completar tarea")
    print("4. Salir")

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

def completar_tareas():
    ver_tareas()
    if len(tareas) == 0:
        return
    try:
        numero = int(input("¿Que numero de tarea completaste? "))
        if 1 <= numero <= len(tareas):
            tarea = tareas.pop(numero - 1)
            guardar_tareas()
            print(f"Tarea . '{tarea}' completada y eliminada.")
        else:
            print("Numero fuera de rango.")
    except ValueError:
        print("Escribe un numero valido.")

def main():
    global tareas
    tareas = cargar_tareas()
    while True:
        mostrar_menu()
        opcion = input("Eligue una opcion: ")

        if opcion == "1":
            agregar_tarea()
            guardar_tareas()
        elif opcion == "2":
            ver_tareas()
        elif opcion == "3":
            completar_tareas()
        elif opcion == "4":
            print("Adios!")
            break
        else:
            print("Opcion no valida")
main()