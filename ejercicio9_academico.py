nombres_estudiantes = []
codigos_estudiantes = []
promedios_estudiantes = []
estados_estudiantes = []

print("\nBienvenido al sistema academico")

while True:
    print("====== Menu ======")
    print("1. Registrar estudiante")
    print("2. Ver reporte")
    print("3. Buscar estudiante")
    print("4. Salir")
    print("==================")

    opcion = input("Que desea hacer: ")

    if opcion == "1":
        nombre = input("Nombre del estudiante: ")
        codigo = int(input("Codigo: "))

        nota1 = float(input("Nota 1: "))
        nota2 = float(input("Nota 2: "))
        nota3 = float(input("Nota 3: "))

        promedio = (nota1 + nota2 + nota3) / 3

        if promedio >= 3.0:
            estado = "APROBADO"
        else:
            estado = "REPROBADO"

        nombres_estudiantes.append(nombre)
        codigos_estudiantes.append(codigo)
        promedios_estudiantes.append(promedio)
        estados_estudiantes.append(estado)

        print("Promedio:", promedio)
        print("Estado:", estado)

    elif opcion == "2":
        if len(nombres_estudiantes) == 0:
            print("No hay estudiantes registrados")
        else:
            print("\n--- Reporte academico ---")
            aprobados = 0
            reprobados = 0
            for i in range(len(nombres_estudiantes)):
                print(nombres_estudiantes[i], "| Promedio:", round(promedios_estudiantes[i], 2), "| Estado:", estados_estudiantes[i])
                if estados_estudiantes[i] == "APROBADO":
                    aprobados = aprobados + 1
                else:
                    reprobados = reprobados + 1
            print("Aprobados:", aprobados)
            print("Reprobados:", reprobados)

    elif opcion == "3":
        codigo = int(input("Ingrese el codigo del estudiante: "))

        posicion = -1
        for i in range(len(codigos_estudiantes)):
            if codigos_estudiantes[i] == codigo:
                posicion = i

        if posicion == -1:
            print("Estudiante no encontrado")
        else:
            print("Nombre:", nombres_estudiantes[posicion])
            print("Promedio:", round(promedios_estudiantes[posicion], 2))
            print("Estado:", estados_estudiantes[posicion])

    elif opcion == "4":
        print("Hasta luego")
        break
    else:
        print("Opcion no valida")