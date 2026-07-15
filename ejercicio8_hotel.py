numeros_habitaciones = []
tipos_habitaciones = []
precios_habitaciones = []
estado_habitaciones = []

nombres_huespedes = []
documentos_huespedes = []

reserva_habitacion = []
reserva_huesped = []
reserva_noches = []
reserva_costo = []

print("\nBienvenido al sistema del hotel")

while True:
    print("\n====== Menu ======")
    print("\n1. Registrar habitacion")
    print("2. Registrar huesped")
    print("3. Hacer reserva")
    print("4. Cancelar reserva")
    print("5. Ver disponibilidad")
    print("6. Salir")
    print("==================")

    opcion = input("Que desea hacer: ")

    if opcion == "1":
        numero = int(input("Numero de habitacion: "))
        tipo = input("Tipo (sencilla/doble/suite): ")
        precio = float(input("Precio por noche: "))
        numeros_habitaciones.append(numero)
        tipos_habitaciones.append(tipo)
        precios_habitaciones.append(precio)
        estado_habitaciones.append("libre")
        print("Habitacion registrada")

    elif opcion == "2":
        nombre = input("Nombre del huesped: ")
        documento = int(input("Numero de documento: "))
        nombres_huespedes.append(nombre)
        documentos_huespedes.append(documento)
        print("Huesped registrado")

    elif opcion == "3":
        documento = int(input("Documento del huesped: "))
        numero_hab = int(input("Numero de habitacion: "))
        noches = int(input("Numero de noches: "))

        pos_huesped = -1
        for i in range(len(documentos_huespedes)):
            if documentos_huespedes[i] == documento:
                pos_huesped = i

        pos_hab = -1
        for i in range(len(numeros_habitaciones)):
            if numeros_habitaciones[i] == numero_hab:
                pos_hab = i

        if pos_huesped == -1:
            print("Huesped no encontrado")
        elif pos_hab == -1:
            print("Habitacion no encontrada")
        elif estado_habitaciones[pos_hab] == "ocupada":
            print("Esa habitacion ya esta reservada")
        else:
            costo = precios_habitaciones[pos_hab] * noches
            estado_habitaciones[pos_hab] = "ocupada"
            reserva_habitacion.append(numero_hab)
            reserva_huesped.append(nombres_huespedes[pos_huesped])
            reserva_noches.append(noches)
            reserva_costo.append(costo)
            print("Reserva hecha para", nombres_huespedes[pos_huesped])
            print("Costo total:", costo)

    elif opcion == "4":
        numero_hab = int(input("Numero de habitacion a cancelar: "))

        posicion = -1
        for i in range(len(reserva_habitacion)):
            if reserva_habitacion[i] == numero_hab:
                posicion = i

        if posicion == -1:
            print("No hay reserva para esa habitacion")
        else:
            reserva_habitacion.pop(posicion)
            reserva_huesped.pop(posicion)
            reserva_noches.pop(posicion)
            reserva_costo.pop(posicion)
            for i in range(len(numeros_habitaciones)):
                if numeros_habitaciones[i] == numero_hab:
                    estado_habitaciones[i] = "libre"
            print("Reserva cancelada")

    elif opcion == "5":
        if len(numeros_habitaciones) == 0:
            print("No hay habitaciones registradas")
        else:
            print("\n--- Habitaciones ---")
            for i in range(len(numeros_habitaciones)):
                print("Hab", numeros_habitaciones[i], "|", tipos_habitaciones[i], "| $", precios_habitaciones[i], "| Estado:", estado_habitaciones[i])

    elif opcion == "6":
        print("Hasta luego")
        break
    else:
        print("Opcion no valida")