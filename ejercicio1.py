#registro de estudiantes
print("\n---Sistema de Registro de estudiantes---")
print("Bienvenido! llena la siguiente información:")

estudiantes = []

nombre = input("Escribe el nombre del estudiante: ")
edad = int(input("Escribe la edad del estudiante: "))
nota1 = float(input("Escribe la nota 1: "))
nota2 = float(input("Escribe la nota 2: "))
nota3 = float(input("Escribe la nota 3: "))
notaPromedio = (nota1 + nota2 + nota3) / 3

estudiantes.append({
    "nombre": nombre,
    "edad": edad,
    "nota1": nota1,
    "nota2": nota2,
    "nota3": nota3,
    "promedio": notaPromedio
})

if notaPromedio >= 3.0:
    print("\nEl estudiante", nombre, "aprueba con un promedio de:", round(notaPromedio, 2))
else:
    print("\nEl estudiante", nombre, "reprueba con un promedio de:", round(notaPromedio, 2))


def menu():
    print("\n=========================================================")
    print("--- Selecciona la opción que deseas realizar (1 al 3) ---")
    print("=========================================================")
    print("1. Registrar más estudiantes")
    print("2. Lista de estudiantes registrados")
    print("3. Cerrar registro")
    print("=========================================================")

    opcion = input("Ingrese una opción: ")

    if opcion == "1":
        print("Llena estos datos:")
        nombreNuevo = input("Escribe el nombre del estudiante: ")
        edadNuevo = int(input("Escribe la edad del estudiante: "))
        nota1Nuevo = float(input("Escribe la nota 1: "))
        nota2Nuevo = float(input("Escribe la nota 2: "))
        nota3Nuevo = float(input("Escribe la nota 3: "))
        notaPromedioNuevo = (nota1Nuevo + nota2Nuevo + nota3Nuevo) / 3

        estudiantes.append({
            "nombre": nombreNuevo,
            "edad": edadNuevo,
            "nota1": nota1Nuevo,
            "nota2": nota2Nuevo,
            "nota3": nota3Nuevo,
            "promedio": notaPromedioNuevo
        })

        if notaPromedioNuevo >= 3.0:
            print("El estudiante", nombreNuevo, "aprueba con un promedio de:", round(notaPromedioNuevo, 2))
        else:
            print("El estudiante", nombreNuevo, "reprueba con un promedio de:", round(notaPromedioNuevo, 2))

        menu()

    elif opcion == "2":
        print("--- Lista de estudiantes registrados ---")
        print("")
        for est in estudiantes:
            print("")
            print("Nombre:", est["nombre"])
            print("Edad:", est["edad"])
            print("Nota 1:", est["nota1"])
            print("Nota 2:", est["nota2"])
            print("Nota 3:", est["nota3"])
            print("Promedio:", round(est["promedio"], 2))
        menu()

    elif opcion == "3":
        print("Gracias, vuelve pronto")

    else:
        print("Opción no válida")
        menu()

menu()