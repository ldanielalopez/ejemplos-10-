nombres_pacientes = []
documentos_pacientes = []
telefonos_pacientes = []

citas_documento = []
citas_fecha = []
citas_hora = []
citas_nombre = []

print("\nBienvenido al sistema de citas medicas")

while True:
    print("====== Menu ======")
    print("1. Registrar paciente")
    print("2. Programar cita")
    print("3. Cancelar cita")
    print("4. Ver agenda del dia")
    print("5. Salir")
    print("==================")

    opcion = input("Que desea hacer: ")

    if opcion == "1":
        print("\n--- Digita estos datos ---")
        nombre = input("Nombre del paciente: ")
        documento = input("Numero de documento: ")
        telefono = int(input("Telefono: "))
        nombres_pacientes.append(nombre)
        documentos_pacientes.append(documento)
        telefonos_pacientes.append(telefono)
        print("Paciente registrado")

    elif opcion == "2":
        print("\n--- Programar cita ---")
        documento = int(input("Documento del paciente: "))
        fecha = int(input("Fecha (dd/mm/aaaa): "))
        hora = input("Hora (ejemplo 10:00): ")

        pos_paciente = -1 # Variable para almacenar la posicion del paciente en la lista, se inicializa en -1 para indicar que no se ha encontrado
        for i in range(len(documentos_pacientes)): # Se recorre la lista de documentos_pacientes utilizando un ciclo for con un rango basado en la longitud de la lista
            if documentos_pacientes[i] == documento: # Si el documento del paciente en la lista de documentos_pacientes es igual al documento ingresado por el usuario, se asigna la posicion del paciente a la variable pos_paciente
                pos_paciente = i

        if pos_paciente == -1: # Si la variable pos_paciente sigue siendo -1 despues de recorrer toda la lista, significa que no se encontro el paciente
            print("Paciente no encontrado, registrelo primero")
        else:
            horario_ocupado = False
            for i in range(len(citas_fecha)):
                if citas_fecha[i] == fecha and citas_hora[i] == hora:
                    horario_ocupado = True

            if horario_ocupado:
                print("Ese horario ya esta ocupado")
            else:
                citas_documento.append(documento)
                citas_fecha.append(fecha)
                citas_hora.append(hora)
                citas_nombre.append(nombres_pacientes[pos_paciente])
                print("Cita programada para", nombres_pacientes[pos_paciente], "el", fecha, "a las", hora)

    elif opcion == "3":
        print("\n--- Cancelar cita ---")
        documento = int(input("Documento del paciente: "))
        fecha = int(input("Fecha de la cita: "))

        posicion = -1
        for i in range(len(citas_documento)):
            if citas_documento[i] == documento and citas_fecha[i] == fecha:
                posicion = i

        if posicion == -1:
            print("No se encontro esa cita")
        else:
            citas_documento.pop(posicion)
            citas_fecha.pop(posicion)
            citas_hora.pop(posicion)
            citas_nombre.pop(posicion)
            print("Cita cancelada")

    elif opcion == "4":
        fecha = int(input("Ver agenda del dia (dd/mm/aaaa): "))

        hay_citas = False
        print("\n--- Agenda del", fecha, "---")
        for i in range(len(citas_fecha)):
            if citas_fecha[i] == fecha:
                print(citas_hora[i], "-", citas_nombre[i])
                hay_citas = True

        if not hay_citas:
            print("No hay citas para ese dia")

    elif opcion == "5":
        print("Hasta luego")
        break
    else:
        print("Opcion no valida")