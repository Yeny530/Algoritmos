# ============================================================
# ALGORITMOS DE LA FUNCIÓN "SI" - PSeInt a Python
# ============================================================


# ============================================================
# 1. Determinar si un número es positivo, negativo o cero
# ============================================================
# Descripción:
#   Determina si el número ingresado por el usuario es positivo,
#   negativo o igual a cero.
# Entradas:
#   - numero (int): número ingresado por el usuario.
# Proceso:
#   - Se compara el número con cero.
# Salida:
#   - Muestra si es positivo, negativo o cero.
# ============================================================

def numero_signo():
    numero = int(input("Ingrese un número: "))

    if numero > 0:
        print("El número es positivo.")
    elif numero < 0:
        print("El número es negativo.")
    else:
        print("El número es cero.")



# ============================================================
# 2. Verificar si una persona es mayor o menor de edad
# ============================================================
# Descripción:
#   Determina si la persona tiene 18 años o más.
# Entradas:
#   - edad (int): edad de la persona.
# Proceso:
#   - Compara la edad con 18.
# Salida:
#   - Muestra si es mayor o menor de edad.
# ============================================================

def mayor_edad():
    edad = int(input("Ingrese su edad: "))

    if edad >= 18:
        print("Usted es mayor de edad.")
    else:
        print("Usted es menor de edad.")



# ============================================================
# 3. Determinar si un número es par o impar
# ============================================================
# Descripción:
#   Verifica si un número es divisible entre 2.
# Entradas:
#   - numero (int): número ingresado.
# Proceso:
#   - Se usa el operador módulo (%) para determinar si es par.
# Salida:
#   - Muestra si es par o impar.
# ============================================================

def par_o_impar():
    numero = int(input("Ingrese un número: "))

    if numero % 2 == 0:
        print("El número es par.")
    else:
        print("El número es impar.")



# ============================================================
# 4. Calcular descuento según el monto de compra
# ============================================================
# Descripción:
#   Calcula el descuento del 10% si la compra supera $1000.
# Entradas:
#   - compra (float): monto total de la compra.
# Proceso:
#   - Aplica un 10% de descuento si el monto es mayor a 1000.
# Salida:
#   - Muestra el descuento y el total a pagar.
# ============================================================

def descuento_compra():
    compra = float(input("Ingrese el monto de su compra: "))

    if compra > 1000:
        descuento = compra * 0.10
        total = compra - descuento
        print(f"Descuento aplicado: ${descuento:.2f}")
        print(f"Total a pagar: ${total:.2f}")
    else:
        print("No aplica descuento.")



# ============================================================
# 5. Determinar si un año es bisiesto
# ============================================================
# Descripción:
#   Verifica si un año es bisiesto según las reglas del calendario.
# Entradas:
#   - anio (int): año ingresado.
# Proceso:
#   - Se analiza la divisibilidad entre 4, 100 y 400.
# Salida:
#   - Muestra si el año es bisiesto o no.
# ============================================================

def anio_bisiesto():
    anio = int(input("Ingrese un año: "))

    if (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0):
        print("El año es bisiesto.")
    else:
        print("El año no es bisiesto.")



# ============================================================
# 6. Validar contraseña de acceso
# ============================================================
# Descripción:
#   Comprueba si la contraseña ingresada coincide con la correcta.
# Entradas:
#   - contrasena (str): contraseña ingresada por el usuario.
# Proceso:
#   - Compara con la contraseña predeterminada.
# Salida:
#   - Muestra “Acceso permitido” o “Acceso denegado”.
# ============================================================

def validar_contrasena():
    contrasena_correcta = "clave123"
    contrasena_ingresada = input("Ingrese la contraseña: ")

    if contrasena_ingresada == contrasena_correcta:
        print("Acceso permitido.")
    else:
        print("Acceso denegado.")



# ============================================================
# 7. Determinar el tipo de triángulo
# ============================================================
# Descripción:
#   Clasifica un triángulo según las longitudes de sus lados.
# Entradas:
#   - a, b, c (float): longitudes de los lados.
# Proceso:
#   - Se comparan los lados entre sí.
# Salida:
#   - Muestra si es equilátero, isósceles o escaleno.
# ============================================================

def tipo_triangulo():
    a = float(input("Ingrese el primer lado: "))
    b = float(input("Ingrese el segundo lado: "))
    c = float(input("Ingrese el tercer lado: "))

    if a == b == c:
        print("El triángulo es equilátero.")
    elif a == b or b == c or a == c:
        print("El triángulo es isósceles.")
    else:
        print("El triángulo es escaleno.")



# ============================================================
# 8. Determinar si un estudiante aprueba o reprueba
# ============================================================
# Descripción:
#   Evalúa si la nota ingresada es suficiente para aprobar.
# Entradas:
#   - nota (float): calificación del estudiante.
# Proceso:
#   - Se compara con el valor mínimo 3.0.
# Salida:
#   - Muestra “Aprobado” o “Reprobado”.
# ============================================================

def aprobar_estudiante():
    nota = float(input("Ingrese la nota del estudiante: "))

    if nota >= 3.0:
        print("El estudiante aprobó.")
    else:
        print("El estudiante reprobó.")



# ============================================================
# 9. Determinar si un número es múltiplo de otro
# ============================================================
# Descripción:
#   Comprueba si el primer número es divisible entre el segundo.
# Entradas:
#   - num1, num2 (int): números a evaluar.
# Proceso:
#   - Se calcula el residuo de la división.
# Salida:
#   - Muestra si es múltiplo o no.
# ============================================================

def es_multiplo():
    num1 = int(input("Ingrese el primer número: "))
    num2 = int(input("Ingrese el segundo número: "))

    if num1 % num2 == 0:
        print("El primer número es múltiplo del segundo.")
    else:
        print("El primer número NO es múltiplo del segundo.")



# ============================================================
# 10. Determinar si una persona puede votar
# ============================================================
# Descripción:
#   Verifica si cumple con la edad mínima y nacionalidad requerida.
# Entradas:
#   - edad (int)
#   - nacionalidad (str)
# Proceso:
#   - Usa condición compuesta con AND.
# Salida:
#   - Muestra si puede o no votar.
# ============================================================

def puede_votar():
    edad = int(input("Ingrese su edad: "))
    nacionalidad = input("Ingrese su nacionalidad: ")

    if edad >= 18 and nacionalidad.lower() == "colombiana":
        print("Puede votar.")
    else:
        print("No puede votar.")
