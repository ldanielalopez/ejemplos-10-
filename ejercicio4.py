# analizador de palabras, cantidad de caracteres, numero de vocales y operaciones basicas relacionadas con procesamiento de texto

def analizarTexto(): # Analizar un texto ingresado por el usuario
    print("\n====== Analizar Texto ======")
    texto = input("Ingrese un texto: ")

    cantidadPalabras = len(texto.split()) # Contar la cantidad de palabras dividiendo el texto por espacios. #split() devuelve una lista de palabras, y len() cuenta cuántas palabras hay en esa lista.
    cantidadCaracteres = len(texto) # Contar la cantidad de caracteres
    cantidadVocales = sum(1 for letra in texto if letra.lower() in 'aeiou') # Contar la cantidad de vocales

    print("\n====== Resumen del análisis ======")
    print("Texto analizado:", texto)
    print("Cantidad de palabras:", cantidadPalabras)
    print("Cantidad de caracteres:", cantidadCaracteres)
    print("Cantidad de vocales:", cantidadVocales)

#operaciones basicas relacionadas con procesamiento de texto
def operacionesBasicas():
    print("\n====== Operaciones Básicas ======")
    texto = input("Ingrese un texto: ")
    palabrasMayusculas = texto.upper() # Convertir el texto a mayúsculas
    palabrasMinusculas = texto.lower() # Convertir el texto a minúsculas

    print("Palabra en mayúsculas:", palabrasMayusculas)
    print("Palabra en minúsculas:", palabrasMinusculas)

opcion = 0
while opcion != 3:
    print("\n====== Menú ======")
    print("1. Analizar texto")
    print("2. Operaciones básicas")
    print("3. Salir")

    opcion = int(input("Seleccione una opción: "))

    if opcion == 1:
        analizarTexto()
    elif opcion == 2:
        operacionesBasicas()
    elif opcion == 3:
        print("Saliendo del programa...")
    else:
        print("Opción no válida, por favor seleccione una opción del menú.")