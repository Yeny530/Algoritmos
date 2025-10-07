# ============================================================
# ALGORITMOS DE LA FUNCIÓN "SEGÚN" - PSeInt a Python
# ============================================================


# ============================================================
# 1. Mostrar color según número
# ============================================================
# Descripción:
#   Muestra un color dependiendo del número ingresado (1 a 3).
# Entradas:
#   - opcion (int): número entre 1 y 3.
# Proceso:
#   - Usa estructura match-case para decidir el color.
# Salida:
#   - Color correspondiente o mensaje de error.
# ============================================================

def color_por_numero():
    opcion = int(input("Ingrese un número (1-3): "))

    match opcion:
        case 1:
            print("Rojo")
        case 2:
            print("Verde")
        case 3:
            print("Azul")
        case _:
            print("Número no válido.")



# ============================================================
# 2. Categoría de producto según código
# ============================================================
# Descripción:
#   Asigna una categoría al producto según el número ingresado.
# Entradas:
#   - codigo (int): número del 1 al 5.
# Proceso:
#   - Se usa una estructura match-case.
# Salida:
#   - Categoría del producto o mensaje de error.
# ============================================================

def categoria_producto():
    codigo = int(input("Ingrese el código de producto (1-5): "))

    match codigo:
        case 1:
            print("Electrónica")
        case 2:
            print("Ropa")
        case 3:
            print("Alimentos")
        case 4:
            print("Hogar")
        case 5:
            print("Juguetes")
        case _:
            print("Código no válido.")



# ============================================================
# 3. Nota cualitativa según valor numérico
# ============================================================
# Descripción:
#   Convierte una nota numérica (1-5) en su descripción cualitativa.
# Entradas:
#   - nota (int)
# Proceso:
#   - Asigna palabras como “Excelente”, “Bueno”, etc.
# Salida:
#   - Concepto cualitativo.
# ============================================================

def concepto_nota():
    nota = int(input("Ingrese la nota (1-5): "))

    match nota:
        case 1:
            print("Deficiente")
        case 2:
            print("Insuficiente")
        case 3:
            print("Aceptable")
        case 4:
            print("Bueno")
        case 5:
            print("Excelente")
        case _:
            print("Nota no válida.")



# ============================================================
# 4. Mostrar el nombre del mes según su número
# ============================================================
# Descripción:
#   Muestra el nombre del mes correspondiente a su número (1 a 12).
# Entradas:
#   - num (int)
# Proceso:
#   - Se asocia cada número con un mes.
# Salida:
#   - Nombre del mes o mensaje de error.
# ============================================================

def mes_por_numero():
    num = int(input("Ingrese un número de mes (1-12): "))

    match num:
        case 1:
            print("Enero")
        case 2:
            print("Febrero")
        case 3:
            print("Marzo")
        case 4:
            print("Abril")
        case 5:
            print("Mayo")
        case 6:
            print("Junio")
        case 7:
            print("Julio")
        case 8:
            print("Agosto")
        case 9:
            print("Septiembre")
        case 10:
            print("Octubre")
        case 11:
            print("Noviembre")
        case 12:
            print("Diciembre")
        case _:
            print("Número no válido.")



# ============================================================
# 5. Determinar estación del año según el mes
# ============================================================
# Descripción:
#   Indica la estación del año de acuerdo con el número del mes.
# Entradas:
#   - mes (int)
# Proceso:
#   - Usa agrupación de valores en match-case.
# Salida:
#   - Estación o mensaje de error.
# ============================================================

def estacion_por_mes():
    mes = int(input("Ingrese el número del mes (1-12): "))

    match mes:
        case 12 | 1 | 2:
            print("Invierno")
        case 3 | 4 | 5:
            print("Primavera")
        case 6 | 7 | 8:
            print("Verano")
        case 9 | 10 | 11:
            print("Otoño")
        case _:
            print("Mes no válido.")



# ============================================================
# 6. Determinar día de la semana según número
# ============================================================
# Descripción:
#   Devuelve el nombre del día de la semana.
# Entradas:
#   - dia (int)
# Proceso:
#   - Asigna el nombre con match-case.
# Salida:
#   - Día de la semana o mensaje de error.
# ============================================================

def dia_semana():
    dia = int(input("Ingrese un número de día (1-7): "))

    match dia:
        case 1:
            print("Lunes")
        case 2:
            print("Martes")
        case 3:
            print("Miércoles")
        case 4:
            print("Jueves")
        case 5:
            print("Viernes")
        case 6:
            print("Sábado")
        case 7:
            print("Domingo")
        case _:
            print("Número no válido.")



# ============================================================
# 7. Clasificar nivel académico según nota
# ============================================================
# Descripción:
#   Asigna nivel académico (Bajo, Medio, Alto) según la nota.
# Entradas:
#   - nota (int)
# Proceso:
#   - Asigna valor de texto dependiendo del rango.
# Salida:
#   - Nivel académico.
# ============================================================

def nivel_academico():
    nota = int(input("Ingrese la nota (1-5): "))

    match nota:
        case 1 | 2:
            print("Bajo")
        case 3:
            print("Medio")
        case 4 | 5:
            print("Alto")
        case _:
            print("Nota no válida.")
