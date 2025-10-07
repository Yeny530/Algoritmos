# ============================================================
# Documento 4: Actividades de la Guía de Algoritmia Básica
# ============================================================

# 1) Algoritmo HolaMundo
def guia_hola_mundo():
    print("Hola, mundo!")


# 2) Crear un algoritmo que pida dos números y los muestre en pantalla
def guia_pedir_dos_numeros():
    a = float(input("Ingrese num1: "))
    b = float(input("Ingrese num2: "))
    print("Número 1:", a, "Número 2:", b)


# 3) Diseñar algoritmo que solicite nombre y edad y los imprima
def guia_nombre_edad():
    nombre = input("Ingrese nombre: ")
    edad = int(input("Ingrese edad: "))
    print(f"Nombre: {nombre}, Edad: {edad}")


# 4) Mostrar fecha y hora actual (usa datetime)
def guia_fecha_hora():
    from datetime import datetime
    print("Fecha y hora actuales:", datetime.now())


# 5) Algoritmo que pida dos números y muestre suma, resta, mult, div
def guia_operaciones_basicas():
    a = float(input("Ingrese a: ")); b = float(input("Ingrese b: "))
    print("Suma:", a+b, "Resta:", a-b, "Mult:", a*b, "Div:", (a/b if b!=0 else "Inf"))


# 6) Mostrar primeros 10 números naturales con un ciclo Para
def guia_primeros_10_para():
    for i in range(1,11):
        print(i)


# 7) Tabla de multiplicar hasta 10 (ya incluido antes, repetido)
def guia_tabla_multiplicar():
    num = int(input("Ingrese número: "))
    for i in range(1,11):
        print(f"{num} x {i} = {num*i}")


# 8) Sumar numeros del 1 al 100 con ciclo Mientras (ya incluido arriba)
def guia_sumar_1_100():
    print(sum(range(1,101)))


# 9) Pedir numero y contar dígitos (ya incluido anteriormente)
def guia_contar_digitos():
    num = abs(int(input("Ingrese número: ")))
    if num == 0: print("1"); return
    cnt = 0
    while num>0:
        num//=10; cnt+=1
    print("Cantidad de dígitos:", cnt)


# 10) Mostrar impares entre 1 y 50 (ya implementado arriba)
def guia_impares_1_50():
    print([i for i in range(1,51) if i%2!=0])


# 11) Arreglo de 5 nombres e imprimirlos (ya incluido)
def guia_almacenar_5_nombres():
    lista = [input(f"Nombre {i+1}: ") for i in range(5)]
    print(lista)


# 12) Contar vocales en una palabra (ya incluido)
def guia_contar_vocales():
    palabra = input("Palabra: ").lower()
    print(sum(1 for c in palabra if c in "aeiou"))


# 13) Promedio de 10 números en arreglo
def guia_promedio_10_numeros():
    nums = []
    for i in range(10):
        nums.append(float(input(f"n{i+1}: ")))
    print("Promedio:", sum(nums)/len(nums))


# 14) Ordenar arreglo (burbuja) - ya incluido, versión con entrada de 5 números
def guia_burbuja_5():
    arr = []
    for i in range(5):
        arr.append(int(input(f"Ingrese número {i+1}: ")))
    n = len(arr)
    for i in range(n):
        for j in range(0,n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    print("Ordenado:", arr)


# 15) Invertir palabra (ya incluido)
def guia_invertir_palabra():
    s = input("Ingrese palabra: ")
    print(s[::-1])


# 16) Buscar un número en arreglo (ejemplo interactivo)
def guia_buscar_numero():
    arr = [int(x) for x in input("Ingrese lista de números separados por espacio: ").split()]
    num = int(input("Número a buscar: "))
    if num in arr:
        print("Número encontrado en posición", arr.index(num))
    else:
        print("Número no encontrado")


# 17) Sumar vector con matriz (interpretación: sumar vector a cada fila)
def guia_sumar_vector_matriz():
    filas = int(input("Filas de matriz: "))
    cols = int(input("Columnas de matriz: "))
    matriz = []
    print("Ingrese filas (valores separados por espacio):")
    for _ in range(filas):
        matriz.append([int(x) for x in input().split()])
    print("Ingrese vector (separado por espacio):")
    vector = [int(x) for x in input().split()]
    if len(vector) != cols:
        print("Vector y columnas incompatibles")
        return
    resultado = [[matriz[i][j] + vector[j] for j in range(cols)] for i in range(filas)]
    print("Resultado:")
    for row in resultado:
        print(row)


# 18) Juego batalla naval (ya incluido antes; here is a minimal interactive variant)
def guia_batalla_naval_interactiva():
    # tablero 5x5, jugador coloca 3 barcos, otro jugador no simulado aquí (simplificada)
    barcos = set()
    print("Ingrese 3 posiciones de barco (fila col) 0-4:")
    for i in range(3):
        f,c = map(int,input(f"Barco {i+1} (f c): ").split())
        barcos.add((f,c))
    intentos = 0
    while barcos:
        f,c = map(int,input("Dispara (f c): ").split())
        intentos += 1
        if (f,c) in barcos:
            barcos.remove((f,c))
            print("¡Tocado!")
        else:
            print("Agua")
    print(f"Todos los barcos hundidos en {intentos} intentos")
