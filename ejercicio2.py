# Cajero Automático
saldo = 1000000

def cajeroAutomatico():
    global saldo  

    print("=" * 25)
    print("Bienvenido al Sistema de Cajero Automático")
    print("Selecciona la opción que desees realizar (1 al 4)")
    print("===== Menú =====")
    print("1. Consultar saldo")
    print("2. Retirar dinero")
    print("3. Depositar dinero")
    print("4. Salir")
    print("=================")

    opcion = input("Ingresa una opción: ")

    if opcion == "1":
        print("Tu saldo es:", saldo)

    elif opcion == "2":
        monto = int(input("Ingresa el monto a retirar: "))
        if monto > 0:
            if monto <= saldo:
                saldo = saldo - monto
                print("Retiro exitoso. Nuevo saldo:", saldo)
            else:
                print("Fondos insuficientes.")

    elif opcion == "3":
        monto = int(input("Ingresa el monto a depositar: "))
        if monto > 0:
            saldo = saldo + monto
            print("Depósito exitoso. Nuevo saldo:", saldo)

    elif opcion == "4":
        print("Gracias por usar nuestros servicios, vuelve pronto.")
        return 

    else:
        print("Opción inválida, intenta nuevamente.")

    if opcion != "4":
        cajeroAutomatico()

cajeroAutomatico()