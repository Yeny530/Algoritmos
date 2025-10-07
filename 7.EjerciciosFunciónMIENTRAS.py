# ============================================================
# Documento 3: Actividades de la función MIENTRAS (Ejercicios)
# ============================================================

# (El documento listó 15 ejercicios; aquí están implementados)

# 1) Imprimir los números pares del 2 al 20 usando MIENTRAS
def mientras_pares_2_20():
    i = 2
    while i <= 20:
        print(i)
        i += 2


# 2) Calcular el promedio de un grupo de números hasta que se ingrese -1
def mientras_promedio_hasta_menos_uno():
    suma = 0.0
    cnt = 0
    while True:
        n = float(input("Ingrese número (-1 para terminar): "))
        if n == -1:
            break
        suma += n; cnt += 1
    if cnt > 0:
        print("Promedio:", suma / cnt)
    else:
        print("No ingresó números.")


# 3) Contar cuántos números positivos ingresa un usuario antes de ingresar un número negativo
def mientras_contar_positivos_hasta_negativo():
    cnt = 0
    while True:
        n = float(input("Ingrese número (negativo para terminar): "))
        if n < 0:
            break
        if n > 0: cnt += 1
    print("Cantidad de positivos ingresados:", cnt)


# 4) Pedir números al usuario y detenerse cuando la suma supere 100
def mientras_detener_cuando_suma_supere_100():
    suma = 0
    while suma <= 100:
        n = float(input("Ingrese número: "))
        suma += n
    print("Suma final:", suma)


# 5) Determinar cuántos intentos necesita un usuario para adivinar un número secreto
def mientras_intentos_adivinar():
    secreto = int(input("Defina el número secreto: "))
    cnt = 0
    while True:
        intento = int(input("Adivine el número: "))
        cnt += 1
        if intento == secreto:
            print(f"Adivinó en {cnt} intento(s)")
            break


# 6) Contar cuántos dígitos tiene un número ingresado
def mientras_contar_digitos():
    num = abs(int(input("Ingrese un número entero: ")))
    if num == 0:
        print("Cantidad de dígitos: 1")
        return
    cnt = 0
    while num != 0:
        num //= 10
        cnt += 1
    print("Cantidad de dígitos:", cnt)


# 7) Calcular el factorial de un número ingresado por el usuario
def mientras_factorial():
    n = int(input("Ingrese un número entero no negativo: "))
    if n < 0:
        print("No definido para negativos.")
        return
    res = 1
    i = 1
    while i <= n:
        res *= i
        i += 1
    print(f"Factorial de {n} es {res}")


# 8) Pedir contraseñas hasta que el usuario ingrese la correcta
def mientras_pedir_contrasena_hasta_correcta():
    clave = "secreto"
    while True:
        entrada = input("Ingrese contraseña: ")
        if entrada == clave:
            print("Acceso concedido")
            break
        else:
            print("Incorrecta, intente de nuevo.")


# 9) Sumar los números impares entre 1 y 50
def mientras_sumar_impares_1_50():
    i = 1
    suma = 0
    while i <= 50:
        if i % 2 != 0:
            suma += i
        i += 1
    print("Suma impares 1-50:", suma)


# 10) Leer una lista de calificaciones y detenerse cuando se ingrese un número mayor a 100
def mientras_leer_calificaciones_hasta_mayor_100():
    notas = []
    while True:
        n = float(input("Ingrese nota (>100 para terminar): "))
        if n > 100:
            break
        notas.append(n)
    print("Notas ingresadas:", notas)


# 11) Contar cuántos números menores a 50 ingresa el usuario
def mientras_contar_menores_50():
    cnt = 0
    while True:
        n = float(input("Ingrese número (negativo para terminar): "))
        if n < 0: break
        if n < 50: cnt += 1
    print("Cantidad menores a 50:", cnt)


# 12) Generar la secuencia de Fibonacci hasta superar un valor dado
def mientras_fibonacci_superar_valor():
    limite = int(input("Ingrese límite: "))
    a, b = 0, 1
    seq = []
    while a <= limite:
        seq.append(a)
        a, b = b, a + b
    print("Fibonacci:", seq)


# 13) Simular un cajero automático que permita retiros hasta agotar el saldo
def mientras_cajero_simulado():
    saldo = float(input("Ingrese saldo inicial: "))
    while saldo > 0:
        retiro = float(input(f"Saldo actual {saldo:.2f}. Ingrese retiro (0 para salir): "))
        if retiro == 0:
            break
        if retiro <= saldo:
            saldo -= retiro
            print("Retiro exitoso")
        else:
            print("Fondos insuficientes")
    print("Saldo final:", saldo)


# 14) Contar cuántas veces aparece una vocal en una palabra ingresada
def mientras_contar_vocales():
    palabra = input("Ingrese palabra: ").lower()
    cnt = 0
    i = 0
    while i < len(palabra):
        if palabra[i] in "aeiou":
            cnt += 1
        i += 1
    print("Cantidad de vocales:", cnt)


# 15) Multiplicar un número por sumas sucesivas usando MIENTRAS
def mientras_multiplicar_por_sumas_sucesivas():
    a = int(input("Ingrese multiplicando (a): "))
    b = int(input("Ingrese multiplicador (b >=0): "))
    res = 0
    i = 0
    while i < abs(b):
        res += a
        i += 1
    if b < 0:
        res = -res
    print(f"Resultado: {res}")
