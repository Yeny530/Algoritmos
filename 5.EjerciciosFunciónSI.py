# ============================================================
# Documento 1: Actividades de la función SI (Ejercicios)
# ============================================================

# 1) Determinar si un número es negativo
# Descripción: Indica si un número es negativo.
# Entrada: numero (int)
# Proceso: compara numero < 0
# Salida: imprime si es negativo o no
def actividad_numero_negativo():
    numero = int(input("Ingrese un número: "))
    if numero < 0:
        print("El número es negativo")
    else:
        print("El número no es negativo")


# 2) Verificar si un alumno aprobó o reprobó un examen (nota >= 3.0)
# Entrada: nota (float)
# Salida: mensaje aprobado/reprobado
def actividad_aprobacion_examen():
    nota = float(input("Ingrese la nota del estudiante: "))
    if nota >= 3.0:
        print("El estudiante aprobó")
    else:
        print("El estudiante reprobó")


# 3) Validar permiso en sistema por rol (admin/usuario)
# Entrada: rol (str)
# Salida: acceso permitido/denegado
def actividad_permiso_sistema():
    rol = input("Ingrese su rol (admin/usuario): ")
    if rol.lower() == "admin":
        print("Acceso permitido")
    else:
        print("Acceso denegado")


# 4) Determinar si empleado recibe bono si salario < 2000
# Entrada: salario (float)
# Salida: mensaje bono/no bono
def actividad_bono_empleado():
    salario = float(input("Ingrese su salario: "))
    if salario < 2000:
        print("Usted recibe un bono")
    else:
        print("Usted no recibe un bono")


# 5) Clasificar número: positivo / negativo / cero
# Entrada: numero (int)
# Salida: categoría
def actividad_clasificar_numero():
    numero = int(input("Ingrese un número: "))
    if numero > 0:
        print("El número es positivo")
    elif numero < 0:
        print("El número es negativo")
    else:
        print("El número es cero")


# 6) Verificar si usuario puede votar (edad >=18)
# Entrada: edad (int)
# Salida: puede votar / no puede votar
def actividad_votacion():
    edad = int(input("Ingrese su edad: "))
    if edad >= 18:
        print("Puede votar")
    else:
        print("No puede votar")


# 7) Determinar si persona tiene descuento en transporte según edad
# Entrada: edad (int)
# Salida: tiene descuento / no tiene
def actividad_descuento_transporte():
    edad = int(input("Ingrese su edad: "))
    if edad < 12 or edad > 60:
        print("Usted tiene descuento")
    else:
        print("No tiene descuento")


# 8) Evaluar si triángulo es equilátero (según lados)
# Entrada: lado1, lado2, lado3 (float)
# Salida: mensaje
def actividad_triangulo_equilatero():
    lado1 = float(input("Ingrese lado1: "))
    lado2 = float(input("Ingrese lado2: "))
    lado3 = float(input("Ingrese lado3: "))
    if lado1 == lado2 and lado2 == lado3:
        print("El triángulo es equilátero")
    else:
        print("El triángulo no es equilátero")


# 9) Calcular impuesto a pagar según salario (salario >3000 => 15% else 5%)
# Entrada: salario (float)
# Salida: impuesto calculado
def actividad_calculo_impuesto():
    salario = float(input("Ingrese su salario: "))
    if salario > 3000:
        impuesto = salario * 0.15
    else:
        impuesto = salario * 0.05
    print(f"El impuesto a pagar es: {impuesto:.2f}")


# 10) Determinar si un número es múltiplo de otro
# Entrada: num1, num2 (int)
# Salida: mensaje
def actividad_multiplo():
    num1 = int(input("Ingrese el primer número: "))
    num2 = int(input("Ingrese el segundo número: "))
    if num2 == 0:
        print("No se puede dividir por cero")
    elif num1 % num2 == 0:
        print("El primer número es múltiplo del segundo")
    else:
        print("No es múltiplo")
