# ============================================================
# Documento 2: Actividades de la función SEGÚN (Ejercicios)
# ============================================================

# 1) Determinar el mes del año según número 1-12
def segun_mes_por_numero():
    n = int(input("Ingrese un número (1-12) para el mes: "))
    meses = ["Enero","Febrero","Marzo","Abril","Mayo","Junio",
             "Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"]
    if 1 <= n <= 12:
        print(meses[n-1])
    else:
        print("Número no válido.")


# 2) Identificar tipo de transporte (1=Bus,2=Taxi,... hasta 5)
def segun_transporte_1_5():
    opc = int(input("Ingrese un número (1-5) para tipo de transporte: "))
    mapping = {1:"Bus", 2:"Taxi", 3:"Moto", 4:"Carro", 5:"Bicicleta"}
    print(mapping.get(opc,"Opción no válida"))


# 3) Asignar color a número 1-3 (reiterado)
def segun_color_1_3():
    opc = int(input("Ingrese número 1-3 para color: "))
    colores = {1:"Rojo",2:"Verde",3:"Azul"}
    print(colores.get(opc,"Número no válido"))


# 4) Clasificar un producto según su categoría 1..5
def segun_categoria_producto():
    opc = int(input("Ingrese número categoría (1-5): "))
    cats = {1:"Electrónica",2:"Ropa",3:"Alimentos",4:"Hogar",5:"Juguetes"}
    print(cats.get(opc,"Categoría no válida"))


# 5) Convertir una nota (1-5) a concepto cualitativo
def segun_concepto_nota():
    n = int(input("Ingrese nota 1-5: "))
    conceptos = {1:"Deficiente",2:"Insuficiente",3:"Aceptable",4:"Bueno",5:"Excelente"}
    print(conceptos.get(n,"Nota no válida"))


# 6) Determinar tipo de triángulo según lados (repetido)
def segun_tipo_triangulo():
    a = float(input("a: ")); b = float(input("b: ")); c = float(input("c: "))
    if a == b == c:
        print("Equilátero")
    elif a == b or b == c or a == c:
        print("Isósceles")
    else:
        print("Escaleno")


# 7) Asignar calificación (ej. A/B/C) según puntaje
def segun_asignar_calificacion():
    p = float(input("Ingrese puntaje (0-100): "))
    if p >= 90: print("A")
    elif p >= 80: print("B")
    elif p >= 70: print("C")
    elif p >= 60: print("D")
    else: print("F")


# 8) Identificar tipo de usuario según número (1=Admin,...,5=Salir)
def segun_tipo_usuario():
    n = int(input("Ingrese tipo usuario (1-5): "))
    users = {1:"Admin",2:"Invitado",3:"Cliente",4:"Vendedor",5:"Salir"}
    print(users.get(n,"No válido"))


# 9) Verificar descuento según el día de la semana
def segun_descuento_por_dia():
    dia = input("Ingrese día de la semana: ").lower()
    desc = {"lunes":0,"martes":0.05,"miercoles":0.05,"jueves":0.10,"viernes":0.10,"sabado":0.15,"domingo":0.20}
    print(f"Descuento: {desc.get(dia,0)*100}%")    


# 10) Mostrar tipo de clima según código numérico (ej. 1-5)
def segun_tipo_clima():
    c = int(input("Ingrese código clima (1-5): "))
    mapping = {1:"Soleado",2:"Nublado",3:"Lluvioso",4:"Tormenta",5:"Nevado"}
    print(mapping.get(c,"Código no válido"))


# 11) Indicar estación del año según número de mes (reiterado)
def segun_estacion_por_mes():
    mes = int(input("Ingrese mes 1-12: "))
    if mes in (12,1,2): print("Invierno")
    elif mes in (3,4,5): print("Primavera")
    elif mes in (6,7,8): print("Verano")
    elif mes in (9,10,11): print("Otoño")
    else: print("Mes no válido")


# 12) Validar si número representa día laboral o fin de semana
def segun_dia_laboral_o_fin():
    dia = int(input("Ingrese día (1-Lun ... 7-Dom): "))
    if 1 <= dia <= 5: print("Día laboral")
    elif dia in (6,7): print("Fin de semana")
    else: print("Número no válido")


# 13) Indicar idioma predeterminado según país
def segun_idioma_por_pais():
    pais = input("Ingrese país: ").lower()
    mapping = {"colombia":"español","espana":"español","estados unidos":"inglés","francia":"francés"}
    print(mapping.get(pais,"Inglés"))


# 14) Asignar nivel de prioridad según número
def segun_prioridad():
    n = int(input("Ingrese prioridad (1-Baja 2-Media 3-Alta 4-Urgente): "))
    mapping = {1:"Baja",2:"Media",3:"Alta",4:"Urgente"}
    print(mapping.get(n,"No válido"))


# 15) Mostrar tipo de moneda según país
def segun_moneda_por_pais():
    pais = input("Ingrese país: ").lower()
    mapping = {"colombia":"COP","estados unidos":"USD","españa":"EUR","japon":"JPY"}
    print(mapping.get(pais,"Moneda no definida"))


# 16) Determinar sabor de helado según número elegido
def segun_sabor_helado():
    n = int(input("Ingrese número de sabor (1-Vainilla 2-Chocolate 3-Fresa 4-Mango): "))
    sabores = {1:"Vainilla",2:"Chocolate",3:"Fresa",4:"Mango"}
    print(sabores.get(n,"Elección no válida"))


# 17) Mostrar tipo de combustible según código
def segun_tipo_combustible():
    c = int(input("Ingrese código de combustible (1-4): "))
    mapping = {1:"Gasolina",2:"Diesel",3:"GNC",4:"Eléctrico"}
    print(mapping.get(c,"Código no válido"))


# 18) Indicar categoría de edad según años
def segun_categoria_edad():
    a = int(input("Ingrese edad en años: "))
    if a < 0: print("Edad no válida")
    elif a <= 12: print("Niñez")
    elif a <= 17: print("Adolescencia")
    elif a <= 64: print("Adulto")
    else: print("Adulto mayor")


# 19) Mensaje motivacional según día de la semana
def segun_mensaje_motivacional():
    dia = input("Ingrese día: ").lower()
    mensajes = {"lunes":"Comienza la semana con energía","viernes":"¡Casi fin de semana!","domingo":"Descansa y recarga"}
    print(mensajes.get(dia,"Que tengas un buen día"))


# 20) Asignar código de acceso según rol de usuario
def segun_codigo_acceso_por_rol():
    rol = input("Ingrese rol (admin/usuario/invitado): ").lower()
    codes = {"admin":"ADM123","usuario":"USR123","invitado":"GUEST"}
    print(codes.get(rol,"Sin acceso"))


# 21) Clasificación de película según código de edad
def segun_clasificacion_pelicula():
    c = int(input("Ingrese código de clasificación (1-3): "))
    mapping = {1:"Apta para todo público",2:"Mayores 13",3:"Mayores 18"}
    print(mapping.get(c,"Código no válido"))


# 22) Indicar tipo de dispositivo según número ingresado
def segun_tipo_dispositivo():
    n = int(input("Ingrese número dispositivo (1-Móvil 2-Tablet 3-PC 4-TV): "))
    mapping = {1:"Móvil",2:"Tablet",3:"Ordenador",4:"Smart TV"}
    print(mapping.get(n,"No válido"))


# 23) Asignar tipo de vehículo según número de ruedas
def segun_tipo_vehiculo_por_ruedas():
    ruedas = int(input("Ingrese número de ruedas: "))
    mapping = {2:"Motocicleta",4:"Automóvil",6:"Camión"}
    print(mapping.get(ruedas,"Tipo desconocido"))


# 24) Determinar tipo de material según código
def segun_tipo_material():
    c = int(input("Ingrese código material (1-Madera 2-Metal 3-Plástico 4-Vidrio): "))
    mapping = {1:"Madera",2:"Metal",3:"Plástico",4:"Vidrio"}
    print(mapping.get(c,"Código no válido"))


# 25) Mostrar tipo de comida según categoría ingresada
def segun_tipo_comida():
    c = int(input("Ingrese categoría (1-Entrada 2-Plato fuerte 3-Postre 4-Bebida): "))
    mapping = {1:"Entrada",2:"Plato fuerte",3:"Postre",4:"Bebida"}
    print(mapping.get(c,"No válido"))


# 26) Verificar tipo de documento según número
def segun_tipo_documento():
    n = int(input("Ingrese tipo de documento (1-Cédula 2-Pasaporte 3-TI): "))
    mapping = {1:"Cédula",2:"Pasaporte",3:"Tarjeta de identidad"}
    print(mapping.get(n,"No válido"))


# 27) Tipo de deporte según cantidad de jugadores
def segun_tipo_deporte_por_jugadores():
    n = int(input("Ingrese cantidad de jugadores por equipo: "))
    if n == 11: print("Fútbol")
    elif n == 5: print("Baloncesto")
    elif n == 1 or n == 2: print("Tenis")
    else: print("Otro deporte o modalidad")


# 28) Mostrar tipo de energía según clasificación
def segun_tipo_energia():
    c = int(input("Ingrese código de energía (1-Eléctrica 2-Térmica 3-Eólica 4-Solar): "))
    mapping = {1:"Eléctrica",2:"Térmica",3:"Eólica",4:"Solar"}
    print(mapping.get(c,"No válido"))


# 29) Determinar categoría de tienda según número de sucursal
def segun_categoria_tienda():
    n = int(input("Ingrese número de sucursal: "))
    if n == 1: print("Sucursal principal")
    else: print("Sucursal secundaria")


# 30) Asignar estado de salud según temperatura corporal
def segun_estado_salud_por_temp():
    temp = float(input("Ingrese temperatura corporal en °C: "))
    if temp < 35: print("Hipotermia")
    elif temp <= 37.5: print("Normal")
    elif temp <= 39: print("Fiebre")
    else: print("Fiebre alta")


# 31) Mostrar tipo de alerta según nivel de emergencia
def segun_tipo_alerta():
    n = int(input("Ingrese nivel de alerta (1-Verde 2-Amarilla 3-Roja): "))
    mapping = {1:"Verde (baja)",2:"Amarilla (media)",3:"Roja (alta)"}
    print(mapping.get(n,"Nivel desconocido"))


# 32) Indicar profesión según código ingresado
def segun_profesion_por_codigo():
    c = int(input("Ingrese código de profesión (1-Ingeniero 2-Médico 3-Profesor): "))
    mapping = {1:"Ingeniero",2:"Médico",3:"Profesor"}
    print(mapping.get(c,"Código no mapeado"))


# 33) Asignar puntaje según rendimiento de un examen
def segun_puntaje_por_rendimiento():
    p = float(input("Ingrese puntaje (0-100): "))
    if p >= 90: print("Excelente")
    elif p >= 75: print("Bien")
    elif p >= 60: print("Suficiente")
    else: print("Insuficiente")


# 34) Determinar transporte según distancia
def segun_transporte_por_distancia():
    km = float(input("Ingrese distancia en km: "))
    if km <= 2: print("A pie")
    elif km <= 10: print("Bicicleta")
    elif km <= 50: print("Automóvil")
    else: print("Avión")


# 35) Indicar tipo de evento según número de participantes
def segun_tipo_evento_por_participantes():
    n = int(input("Ingrese número de participantes: "))
    if n <= 10: print("Reunión pequeña")
    elif n <= 100: print("Conferencia/Evento medio")
    else: print("Concierto/Evento masivo")
