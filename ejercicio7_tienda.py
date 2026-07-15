VentasTienda = "Sistema de ventas para una tienda"

# Lista donde se almacenan los productos
productos = []

# Variables globales
totalVentas = 0
cantidadVentas = 0

# Función registrar productos
def registrarProductos():
    print("=\n==================================")
    print("       REGISTRO DE PRODUCTOS       ")
    print("===================================")

    codigo = input("Ingrese el codigo del producto: ")
    nombre = input("Ingrese el nombre del producto: ")
    precio = float(input("Ingrese el precio del producto: "))
    cantidad = int(input("Ingrese la cantidad disponible: "))

    # Tupla del producto
    producto = (codigo, nombre, precio, cantidad)

    # Agregar a la lista
    productos.append(producto)

    print("Producto registrado correctamente.\n")


# Funcion mostrar productos
def mostrarProductos():
    print("=\n=================================")
    print("        LISTA DE PRODUCTOS        ")
    print("==================================")

    if len(productos) == 0:
        print("--------------------------------")
        print("  No hay productos registrados  ")
        print("--------------------------------")

    else:

        for producto in productos:

            print("Codigo:", producto[0])
            print("Nombre:", producto[1])
            print("Precio: $", producto[2])
            print("Stock:", producto[3])
            print("----------------------------")

    print()


# Función realizar ventas
def realizarVentas():

    global totalVentas
    global cantidadVentas
    print("\n==========================")
    print("      REALIZAR VENTA      ")
    print("==========================")

    codigoBuscar = input("Ingrese el codigo del producto que se va a buscar: ")

    encontrado = False

    # Recorrer productos
    for i in range(len(productos)):

        producto = productos[i]

        if producto[0] == codigoBuscar:

            encontrado = True

            print("Producto encontrado:", producto[1])

            cantidadCompra = int(input("Cantidad a comprar: "))

            stock = producto[3]

            # Validar stock
            if cantidadCompra <= stock:

                subtotal = producto[2] * cantidadCompra
                iva = subtotal * 0.19
                total = subtotal + iva

                nuevo_stock = stock - cantidadCompra

                # Actualizar producto
                productos[i] = (
                    producto[0],
                    producto[1],
                    producto[2],
                    nuevo_stock
                )

                totalVentas += total
                cantidadVentas += 1

                print("\n======= FACTURA =======")
                print("Producto:", producto[1])
                print("Cantidad:", cantidadCompra)
                print("Subtotal: $", subtotal)
                print("IVA: $", round(iva, 2))
                print("TOTAL: $", round(total, 2))
                print("=======================\n")

            else:
                print("No hay suficiente stock.")

    if encontrado == False:
        print("Producto no encontrado.")


# Función para buscar productos
def buscarProductos():
    print("=\n================================")
    print("         BUSCAR PRODUCTO         ")
    print("=================================")

    nombreBuscar = input("Ingrese nombre o codigo: ")

    encontrado = False

    for producto in productos:

        if (nombreBuscar.lower() == producto[1].lower() or
                nombreBuscar == producto[0]):

            print("\nProducto encontrado")
            print("Codigo:", producto[0])
            print("Nombre:", producto[1])
            print("Precio: $", producto[2])
            print("Stock:", producto[3])

            encontrado = True

    if encontrado == False:
        print("Producto no encontrado.")

    print()


# Función para mostrar el reporte
def reporteDiario():
    print("=\n=============================")
    print("        REPORTE DIARIO        ")
    print("==============================")

    print("Cantidad de ventas:", cantidadVentas)
    print("Total vendido: $", round(totalVentas, 2))

    if cantidadVentas > 0:

        promedio = totalVentas / cantidadVentas

        print("Promedio por venta: $", round(promedio, 2))

    else:
        print("No hay ventas registradas.")

    print()

# Menu
opcion = 0

while opcion != 6:

    print("==================================")
    print("     SISTEMA VENTAS DE TIENDA     ")
    print("==================================")
    print("1. Registrar producto")
    print("2. Mostrar productos")
    print("3. Realizar venta")
    print("4. Buscar producto")
    print("5. Reporte diario")
    print("6. Salir")
    print("===================================")

    opcion = int(input("Seleccione una opcion: "))

    if opcion == 1:
        registrarProductos()

    elif opcion == 2:
        mostrarProductos()

    elif opcion == 3:
        realizarVentas()

    elif opcion == 4:
        buscarProductos()

    elif opcion == 5:
        reporteDiario()

    elif opcion == 6:
        print("Saliendo del sistema...")

    else:
        print("Opcion invalida.")