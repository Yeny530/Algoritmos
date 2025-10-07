# ============================================================
# GUÍA DE ACTIVIDADES DE ALGORITMIA BÁSICA - PSeInt a Python
# ============================================================


# ============================================================
# 1. Mostrar "Hola Mundo"
# ============================================================
# Descripción:
#   Muestra en pantalla el mensaje “Hola Mundo”.
# Entradas:
#   - Ninguna.
# Proceso:
#   - Imprimir el mensaje.
# Salida:
#   - "Hola Mundo".
# ============================================================

def hola_mundo():
    print("Hola Mundo")



# ============================================================
# 2. Mostrar nombre y edad del usuario
# ============================================================
# Descripción:
#   Solicita el nombre y edad del usuario y los muestra juntos.
# Entradas:
#   - nombre (str)
#   - edad (int)
# Proceso:
#   - Lee los valores y los imprime concatenados.
# Salida:
#   - Nombre y edad.
# ============================================================

def mostrar_datos():
    nombre = input("Ingrese su nombre: ")
    edad = int(input("Ingrese su edad: "))
    print(f"Nombre: {nombre}, Edad: {edad}")



# ============================================================
# 3. Calcular operaciones básicas entre dos números
# ============================================================
# Descripción:
#   Realiza suma, resta, multiplicación y división entre dos números.
# Entradas:
#   - a, b (float)
# Proceso:
#   - Aplica las cuatro operaciones aritméticas básicas.
# Salida:
#   - Resultados de las operaciones.
# ============================================================

def operaciones_basicas():
    a = float(input("Ingrese el primer número: "))
    b = float(input("Ingrese el segundo número: "))

    print("Suma:", a + b)
    print("Resta:", a - b)
    print("Multiplicación:", a * b)

    if b != 0:
        print("División:", a / b)
    else:
        print("No se puede dividir entre 0.")



# ============================================================
# 4. Mostrar la tabla de multiplicar de un número
# ============================================================
# Descripción:
#   Muestra la tabla de multiplicar del número ingresado.
# Entradas:
#   - num (int)
# Proceso:
#   - Utiliza un ciclo para multiplicar desde 1 hasta 10.
# Salida:
#   - Resultados de la tabla.
# ============================================================

def tabla_multiplicar():
    num = int(input("Ingrese un número: "))
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")



# ============================================================
# 5. Calcular la suma del 1 al 100
# ============================================================
# Descripción:
#   Suma todos los números enteros del 1 al 100.
# Entradas:
#   - Ninguna.
# Proceso:
#   - Recorre números del 1 al 100 acumulando su suma.
# Salida:
#   - Total de la suma.
# ============================================================

def sumar_1_a_100():
    i = 1
    suma = 0
    while i <= 100:
        suma += i
        i += 1
    print("La suma del 1 al 100 es:", suma)



# ============================================================
# 6. Mostrar números impares del 1 al 50
# ============================================================
# Descripción:
#   Imprime todos los números impares del 1 al 50.
# Entradas:
#   - Ninguna.
# Proceso:
#   - Se recorre el rango y se verifica si son impares.
# Salida:
#   - Números impares.
# ============================================================

def impares_1_50():
    i = 1
    while i <= 50:
        if i % 2 != 0:
            print(i)
        i += 1



# ============================================================
# 7. Leer y mostrar 5 nombres
# ============================================================
# Descripción:
#   Permite ingresar 5 nombres y luego mostrarlos en una lista.
# Entradas:
#   - nombres (list)
# Proceso:
#   - Se guarda cada nombre ingresado.
# Salida:
#   - Lista con los nombres.
# ============================================================

def leer_nombres():
    nombres = []
    for i in range(5):
        nombre = input(f"Ingrese el nombre {i + 1}: ")
        nombres.append(nombre)
    print("Los nombres ingresados son:", nombres)



# ============================================================
# 8. Contar vocales en una palabra
# ============================================================
# Descripción:
#   Cuenta cuántas vocales contiene una palabra.
# Entradas:
#   - palabra (str)
# Proceso:
#   - Recorre cada letra y cuenta si es vocal.
# Salida:
#   - Cantidad de vocales.
# ============================================================

def contar_vocales():
    palabra = input("Ingrese una palabra: ")
    contador = 0
    for letra in palabra.lower():
        if letra in "aeiou":
            contador += 1
    print(f"La palabra tiene {contador} vocal(es).")



# ============================================================
# 9. Ordenar una lista de números (método burbuja)
# ============================================================
# Descripción:
#   Ordena una lista de números ingresados por el usuario.
# Entradas:
#   - lista (list)
# Proceso:
#   - Usa el método de ordenamiento burbuja.
# Salida:
#   - Lista ordenada.
# ============================================================

def ordenar_numeros():
    lista = []
    n = int(input("¿Cuántos números desea ingresar?: "))

    for i in range(n):
        num = int(input(f"Ingrese el número {i + 1}: "))
        lista.append(num)

    for i in range(len(lista)):
        for j in range(0, len(lista) - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]

    print("Lista ordenada:", lista)



# ============================================================
# 10. Invertir una palabra
# ============================================================
# Descripción:
#   Muestra la palabra escrita al revés.
# Entradas:
#   - palabra (str)
# Proceso:
#   - Utiliza slicing para invertir la cadena.
# Salida:
#   - Palabra invertida.
# ============================================================

def invertir_palabra():
    palabra = input("Ingrese una palabra: ")
    print("Palabra invertida:", palabra[::-1])



# ============================================================
# 11. Buscar un número en una lista
# ============================================================
# Descripción:
#   Verifica si un número se encuentra dentro de una lista.
# Entradas:
#   - lista (list)
#   - numero (int)
# Proceso:
#   - Busca el número con un ciclo.
# Salida:
#   - Indica si el número fue encontrado.
# ============================================================

def buscar_numero():
    lista = [3, 7, 10, 15, 21]
    numero = int(input("Ingrese el número a buscar: "))

    encontrado = False
    for i in range(len(lista)):
        if lista[i] == numero:
            encontrado = True
            print(f"Número encontrado en la posición {i}.")
            break

    if not encontrado:
        print("Número no encontrado.")



# ============================================================
# 12. Juego Batalla Naval (versión simplificada)
# ============================================================
# Descripción:
#   Simula el juego de Batalla Naval en una cuadrícula 5x5.
# Entradas:
#   - Coordenadas de disparo (x, y).
# Proceso:
#   - Se genera un tablero y se simulan disparos.
# Salida:
#   - Mensaje si acierta o falla.
# ============================================================

def batalla_naval():
    tablero = [["~" for _ in range(5)] for _ in range(5)]
    barco_x, barco_y = 2, 3  # posición del barco

    print("¡Bienvenido a Batalla Naval!")
    print("Intenta adivinar la posición del barco (coordenadas de 0 a 4).")

    intentos = 0
    while True:
        x = int(input("Ingrese la coordenada X: "))
        y = int(input("Ingrese la coordenada Y: "))
        intentos += 1

        if x == barco_x and y == barco_y:
            print(f"¡Hundiste el barco en {intentos} intento(s)!")
            break
        else:
            print("¡Agua! Intenta de nuevo.")
