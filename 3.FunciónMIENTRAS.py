# ============================================================
# ALGORITMOS DE LA FUNCIÓN "MIENTRAS" - PSeInt a Python
# ============================================================


# ============================================================
# 1. Contar del 1 al 10
# ============================================================
# Descripción:
#   Muestra los números del 1 al 10 usando un ciclo "mientras".
# Entradas:
#   - Ninguna.
# Proceso:
#   - Inicia i = 1 y se repite mientras i <= 10.
# Salida:
#   - Números del 1 al 10.
# ============================================================

def contar_hasta_10():
    i = 1
    while i <= 10:
        print(i)
        i += 1



# ============================================================
# 2. Sumar números hasta ingresar 0
# ============================================================
# Descripción:
#   Suma todos los números ingresados hasta que el usuario digite 0.
# Entradas:
#   - Números enteros.
# Proceso:
#   - Acumula cada número ingresado.
#   - Finaliza cuando el número sea 0.
# Salida:
#   - Suma total de los números ingresados.
# ============================================================

def suma_hasta_cero():
    suma = 0
    num = int(input("Ingrese un número (0 para salir): "))
    while num != 0:
        suma += num
        num = int(input("Ingrese otro número (0 para salir): "))
    print("La suma total es:", suma)



# ============================================================
# 3. Contar regresivamente del 10 al 1
# ============================================================
# Descripción:
#   Muestra una cuenta regresiva del 10 al 1.
# Entradas:
#   - Ninguna.
# Proceso:
#   - Inicia en 10 y resta 1 hasta llegar a 1.
# Salida:
#   - Números del 10 al 1.
# ============================================================

def contar_regresivo():
    i = 10
    while i >= 1:
        print(i)
        i -= 1



# ============================================================
# 4. Verificar contraseña
# ============================================================
# Descripción:
#   Solicita una contraseña hasta que el usuario la escriba correctamente.
# Entradas:
#   - Contraseña (texto).
# Proceso:
#   - Se repite el ingreso mientras no coincida con la correcta.
# Salida:
#   - Mensaje de acceso concedido.
# ============================================================

def verificar_contrasena():
    contrasena = input("Ingrese la contraseña: ")
    while contrasena != "secreto":
        contrasena = input("Incorrecta, intente nuevamente: ")
    print("Acceso concedido.")



# ============================================================
# 5. Contar la cantidad de dígitos de un número
# ============================================================
# Descripción:
#   Calcula cuántos dígitos tiene un número entero.
# Entradas:
#   - num (int): número ingresado.
# Proceso:
#   - Divide entre 10 en cada iteración hasta llegar a 0.
# Salida:
#   - Cantidad de dígitos.
# ============================================================

def contar_digitos():
    num = int(input("Ingrese un número: "))
    contador = 0
    while num != 0:
        num //= 10
        contador += 1
    print("Cantidad de dígitos:", contador)



# ============================================================
# 6. Calcular promedio de notas hasta ingresar nota negativa
# ============================================================
# Descripción:
#   Calcula el promedio de notas introducidas por el usuario.
# Entradas:
#   - Notas (float).
# Proceso:
#   - Suma las notas mientras sean positivas.
# Salida:
#   - Promedio de notas ingresadas.
# ============================================================

def promedio_notas():
    suma = 0
    contador = 0
    nota = float(input("Ingrese una nota (negativa para terminar): "))

    while nota >= 0:
        suma += nota
        contador += 1
        nota = float(input("Ingrese otra nota (negativa para terminar): "))

    if contador > 0:
        promedio = suma / contador
        print("El promedio es:", promedio)
    else:
        print("No se ingresaron notas.")



# ============================================================
# 7. Mostrar números pares del 2 al 20
# ============================================================
# Descripción:
#   Muestra los números pares desde el 2 hasta el 20.
# Entradas:
#   - Ninguna.
# Proceso:
#   - Inicia en 2 y aumenta de 2 en 2 hasta 20.
# Salida:
#   - Números pares del 2 al 20.
# ============================================================

def pares_hasta_20():
    i = 2
    while i <= 20:
        print(i)
        i += 2



# ============================================================
# 8. Calcular factorial de un número
# ============================================================
# Descripción:
#   Calcula el factorial de un número (n! = n × (n-1) × ... × 1).
# Entradas:
#   - n (int): número positivo.
# Proceso:
#   - Multiplica los números desde 1 hasta n.
# Salida:
#   - Factorial del número.
# ============================================================

def factorial():
    n = int(input("Ingrese un número entero positivo: "))
    i = 1
    resultado = 1

    while i <= n:
        resultado *= i
        i += 1

    print(f"El factorial de {n} es {resultado}.")



# ============================================================
# 9. Calcular suma de números pares hasta 100
# ============================================================
# Descripción:
#   Suma todos los números pares del 1 al 100.
# Entradas:
#   - Ninguna.
# Proceso:
#   - Usa un contador y acumula los números pares.
# Salida:
#   - Suma total.
# ============================================================

def suma_pares_100():
    i = 1
    suma = 0
    while i <= 100:
        if i % 2 == 0:
            suma += i
        i += 1
    print("La suma de los números pares del 1 al 100 es:", suma)



# ============================================================
# 10. Serie Fibonacci hasta un límite
# ============================================================
# Descripción:
#   Genera los números de la serie Fibonacci hasta un límite dado.
# Entradas:
#   - limite (int): valor máximo de la secuencia.
# Proceso:
#   - Calcula la secuencia sumando los dos números anteriores.
# Salida:
#   - Números de la serie Fibonacci.
# ============================================================

def fibonacci():
    limite = int(input("Ingrese el valor límite: "))
    a, b = 0, 1
    while a <= limite:
        print(a)
        a, b = b, a + b
