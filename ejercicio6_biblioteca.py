nombres_libros = [] # Lista para almacenar los nombres de los libros
codigos_libros = []
libros_disponibles = []

nombres_estudiantes = []
codigos_estudiantes = []

libros_prestados = []
a_quien_prestado = []

print("\nBienvenido al sistema de biblioteca")

while True:
    print("====== MENU DE OPCIONES ======")
    print("1. Registrar libro")
    print("2. Registrar estudiante")
    print("3. Prestar libro")
    print("4. Devolver libro")
    print("5. Ver libros")
    print("6. Salir")

    opcion = input("Que desea hacer: ")

    if opcion == "1":
        print("\n--- Registrar libro ---")
        nombre = input("Nombre del libro: ")
        codigo = input("Codigo del libro: ")
        nombres_libros.append(nombre)
        codigos_libros.append(codigo) # Agregar el codigo del libro a la lista de codigos
        libros_disponibles.append("si") # Agregar "si" a la lista de disponibilidad para indicar que el libro esta disponible
        print("Libro registrado\n")

    elif opcion == "2":
        print("\n--- Registrar estudiante ---")
        nombre = input("Nombre del estudiante: ")
        codigo = int(input("Codigo del estudiante: "))
        nombres_estudiantes.append(nombre)
        codigos_estudiantes.append(codigo)
        print("Estudiante registrado\n")

    elif opcion == "3":
        print("\n--- Registra la info del libro ---")
        cod_libro = input("Codigo del libro: ")
        cod_estudiante = int(input("Codigo del estudiante: "))

        posicion_libro = -1 # Variable para almacenar la posicion del libro en la lista, se inicializa en -1 para indicar que no se ha encontrado
        for i in range(len(codigos_libros)): # Se recorre la lista de codigos_libros utilizando un ciclo for con un rango basado en la longitud de la lista
            if codigos_libros[i] == cod_libro: # Si el codigo del libro en la lista de codigos_libros es igual al codigo del libro ingresado por el usuario, se asigna la posicion del libro a la variable posicion_libro
                posicion_libro = i # Se asigna la posicion del libro a la variable posicion_libro

        posicion_estudiante = -1 # Variable para almacenar la posicion del estudiante en la lista, se inicializa en -1 para indicar que no se ha encontrado
        for i in range(len(codigos_estudiantes)):
            if codigos_estudiantes[i] == cod_estudiante:
                posicion_estudiante = i
        for i in range(len(codigos_estudiantes)):
            if codigos_estudiantes[i] == cod_estudiante:
                posicion_estudiante = i

        if posicion_libro == -1:
            print("Libro no encontrado")
        elif posicion_estudiante == -1:
            print("Estudiante no encontrado")
        elif libros_disponibles[posicion_libro] == "no":
            print("El libro no esta disponible")
        else:
            libros_disponibles[posicion_libro] = "no"
            libros_prestados.append(cod_libro)
            a_quien_prestado.append(nombres_estudiantes[posicion_estudiante])
            print("Prestamo realizado con exito")

    elif opcion == "4":
        cod_libro = input("Codigo del libro a devolver: ")

        posicion_libro = -1
        for i in range(len(codigos_libros)):
            if codigos_libros[i] == cod_libro:
                posicion_libro = i

        if posicion_libro == -1:
            print("Libro no encontrado")
        elif libros_disponibles[posicion_libro] == "si":
            print("Ese libro no estaba prestado")
        else:
            libros_disponibles[posicion_libro] = "si"
            print("Libro devuelto correctamente")

    elif opcion == "5":
        if len(nombres_libros) == 0:
            print("No hay libros registrados")
        else:
            print("\n--- Lista de libros ---")
            for i in range(len(nombres_libros)):
                print(nombres_libros[i], "|", codigos_libros[i], "| Disponible:", libros_disponibles[i])

    elif opcion == "6":
        print("Hasta luego")
        break
    else:
        print("Opcion no valida")