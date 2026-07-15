#registrar contactos
contactos = []

def registrar_contacto():
    print("\n--- AGREGAR NUEVO CONTACTO ---")
    nombre = input("Nombre del contacto: ")
    telefono = float(input("Teléfono del contacto: "))
    
    contacto = (nombre, telefono) # Crear una tupla con los datos del contacto
    contactos.append(contacto) # Agregar el contacto a la lista de contactos
    
    print("Contacto registrado.")

def mostrarContactos():
    print("\n--- LISTA DE CONTACTOS ---")
    
    if len(contactos) == 0:
        print("No hay contactos registrados.")
    else:
        for contacto in contactos:
            print("\n====== CONTACTO ======")
            print("Nombre:", contacto[0], "| Teléfono:", contacto[1])

def buscarContacto():
    print("\n--- BUSCAR CONTACTO ---")
    
    BuscarNombre = input("Ingrese el nombre del contacto: ")
    
    encontrado = False
    
    for contacto in contactos:
        if BuscarNombre.lower() == contacto[0].lower(): # Buscar por nombre (ignorar mayúsculas)
            print("\nContacto encontrado")
            print("Nombre:", contacto[0], "| Teléfono:", contacto[1])
            encontrado = True # Marcar como encontrado
    
    if not encontrado: # Si no se encontró el contacto, mostrar mensaje
        print("Contacto no encontrado.")
    
def eliminarContacto():
    print("\n--- ELIMINAR CONTACTO ---")
    
    eliminarContacto = input("Ingrese el nombre del contacto a eliminar: ")
    
    encontrado = False
    
    for contacto in contactos:
        if eliminarContacto.lower() == contacto[0].lower(): # Buscar por nombre (ignorar mayúsculas)
            contactos.remove(contacto) # Eliminar el contacto de la lista
            print("Contacto eliminado.")
            encontrado = True # Marcar como encontrado
            break # Salir del ciclo después de eliminar el contacto
    
    if not encontrado: # Si no se encontró el contacto, mostrar mensaje
        print("Contacto no encontrado.")

opcion = 0 # Variable para controlar el menú, se inicializa en 0 para entrar al ciclo while
while opcion != 5: # El ciclo se repetirá hasta que el usuario seleccione la opción 5 para salir
    
    print("\n===================================")
    print(" AGENDA DE CONTACTOS ")
    print("===================================")
    print("1. Registrar contacto")
    print("2. Mostrar contactos")
    print("3. Buscar contacto")
    print("4. Eliminar contacto")
    print("5. Salir")
    print("===================================")
    
    opcion = int(input("Seleccione una opción: "))
    
    if opcion == 1:
        registrar_contacto() # Registrar un nuevo contacto
    
    elif opcion == 2:
        mostrarContactos() # Mostrar la lista de contactos registrados
    
    elif opcion == 3:
        buscarContacto() # Buscar un contacto por nombre
    
    elif opcion == 4:
        eliminarContacto() # Eliminar un contacto por nombre
    
    elif opcion == 5:
        print("Saliendo de la agenda...")
    
    else:
        print("Opción no válida. Por favor, seleccione una opción del 1 al 5.")