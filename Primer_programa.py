def mostrar_menu():
    print("\n--- Gestor de Tareas ---")
    print("1. Agregar tarea")
    print("2. Ver tarea")
    print("3. Salir")

def main():
    while True:
        mostrar_menu()
        opcion = input("Eligue una opcion: ")

        if opcion == "1":
            print("Aqui ira agregar tarea")
        elif opcion == "2":
            print("Aqui ira ver tarea")
        elif opcion == "3":
            print("Adios")
            break
        else:
            print("Opcion no valida")
main()
