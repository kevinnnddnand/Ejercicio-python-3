tareasconjuntos=[]

def agregar_t():
    description=input('Descripcion:')
    Date=input('fecha limite:')
    Prioridad=input('Prioridad:')

    tarea = {
        "descripcion": description,
        "fecha": Date,
        "prioridad": Prioridad
    }

    tareasconjuntos.append(tarea)

def mostrartarea():
    if not tareasconjuntos:
        print("No hay tareas")
    else:
        print(tareasconjuntos)

while True:
    print("1. Agregar tarea")
    print("2. Mostrar tareas")
    print("3. Salir")
    
    opcion = input("Elija una opción: ")
    
    if opcion == "1":
        agregar_t()
    elif opcion == "2":
        mostrartarea()
    elif opcion == "3":
        print("Saliendo...")
        break
    else:
        print("Opción inválida")
