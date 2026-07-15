productos = []
totalVentas = 0
cantidadVentas = 0

def agregar_producto():
    print("--- AGREGAR PRODUCTO ---")

    codigo = input("Código del producto: ")
    nombre = input("Nombre del producto: ")
    precio = float(input("Precio del producto: "))
    stock = int(input("Stock del producto: "))

    producto = (codigo, nombre, precio, stock) # Crear una tupla con los datos del producto
    productos.append(producto) # Agregar el producto a la lista de productos

    print("Producto agregado exitosamente.")

def mostrar_productos():
    print("--- LISTA DE PRODUCTOS ---")

    if len(productos) == 0:
        print("No hay productos registrados.")
    else:
        for producto in productos:
            print("----------------------------")
            print("Código:", producto[0], "| Nombre:", producto[1], "| Precio: $", producto[2], "| Stock:", producto[3])

def valorTotalInventario(): # Calcular el valor total del inventario
    total_inventario = 0

    for producto in productos:
        total_inventario += producto[2] * producto[3] # Precio * Stock

    print("Valor total del inventario: $", total_inventario)

def buscar_producto():

    print("\n--- BUSCAR PRODUCTO ---")

    nombre_buscar = input("Ingrese nombre o codigo: ")

    encontrado = False

    for producto in productos:

        if (nombre_buscar.lower() == producto[1].lower() or 
                nombre_buscar == producto[0]): # Buscar por nombre o código

            print("\nProducto encontrado")
            print("Codigo:", producto[0], "| Nombre:", producto[1], "| Precio: $", producto[2], "| Stock:", producto[3])

            encontrado = True # Marcar como encontrado

    if encontrado == False: # Si no se encontró el producto, mostrar mensaje
        print("Producto no encontrado.")

    print()

opcion = 0 # Variable para controlar el menú, se inicializa en 0 para entrar al ciclo while

while opcion != 5: # El ciclo se repetirá hasta que el usuario seleccione la opción 5 para salir

    print("====================================")
    print("--- CONTROL INVENTARIO DE TIENDA ---")
    print("====================================")
    print("1. Registrar producto")
    print("2. Mostrar productos")
    print("3. Buscar producto")
    print("4. Valor total del inventario")
    print("5. Salir")
    print("===================================")

    opcion = int(input("Seleccione una opcion: ")) # escoger una opcion

    if opcion == 1:
        agregar_producto() # Agregar producto al sistema

    elif opcion == 2:
        mostrar_productos() # Mostrar la lista de productos registrados

    elif opcion == 3:
        buscar_producto() # Buscar un producto por nombre o código

    elif opcion == 4:
        valorTotalInventario() # Calcular el valor total del inventario

    elif opcion == 5:
        print("Saliendo del sistema...") 

    else:
        print("Opcion invalida.")