#2.30. Configuración de perfiles de usuario con **kwargs y arrays:
#Consigna: Escribe una función que reciba una lista de usuarios y sus preferencias de configuración como **kwargs. La función debe devolver un diccionario donde la clave es el nombre del usuario y el valor es un array con las configuraciones aplicadas.

usuarios = ["Ana", "Luis", "María"]

def configurar_perfiles(lista_usuarios, **kwargs):
    configuraciones = []
    for clave, valor in kwargs.items():
        configuraciones.append(f"{clave}: {valor}")

    perfiles = {}
    for usuario in lista_usuarios:
        perfiles[usuario] = configuraciones.copy()

    return perfiles

print(f"Ej 2.30) {configurar_perfiles(usuarios, idioma='es', modo_oscuro=True, notificaciones=False)}")


#2.31. Gestión de una red social con **kwargs y arrays:
#Consigna: Escribe una función que administre publicaciones de una red social. La función debe recibir el nombre del usuario, el texto de la publicación y un número variable de etiquetas usando **kwargs y arrays. Además, debe manejar opciones adicionales como visibilidad pública o privada. La función debe devolver un diccionario con todos los detalles de la publicación.

def publicar(usuario, texto, **kwargs):
    publicacion = {
        "usuario": usuario,
        "texto": texto
    }
    for clave, valor in kwargs.items():
        publicacion[clave] = valor

    return publicacion

print(f"Ej 2.31) {publicar('Juan', 'Mi primer post!', etiquetas=['#hola', '#primerPost'], visibilidad='publica', likes=100)}")


#2.32. Simulación de ventas con tuplas, arrays, y *args:
#Consigna: Una empresa quiere simular las ventas de diferentes productos. Escribe una función que reciba un número variable de ventas (tuplas) donde cada tupla contiene el producto, la cantidad vendida, y el precio por unidad. La función debe devolver el total de ingresos generados por las ventas.

def simular_ventas(*args):
    total_ingresos = 0
    for producto, cantidad, precio in args:
        total_ingresos = total_ingresos + (cantidad * precio)
    return total_ingresos

print(f"Ej 2.32) {simular_ventas(('Producto A', 10, 15.0), ('Producto B', 5, 25.0), ('Producto C', 3, 50.0))}")


#2.33. Sistema de reservas con tuplas y diccionarios:
#Consigna: Un hotel maneja sus reservas utilizando un diccionario donde la clave es la fecha y el valor es una lista de tuplas, cada tupla contiene el nombre del huésped, la habitación asignada y el precio. Escribe una función que permita hacer una nueva reserva verificando primero si la habitación está disponible en la fecha seleccionada.

reservas = {
    "2024-08-15": [("Juan", 101, 150), ("Ana", 102, 180)],
    "2024-08-16": [("Luis", 101, 150)]
}

def nueva_reserva(diccionario, fecha, huesped, habitacion, precio):
    if fecha in diccionario:
        for nombre, hab, costo in diccionario[fecha]:
            if hab == habitacion:
                return f"La habitación {habitacion} ya está ocupada el {fecha}"
        diccionario[fecha].append((huesped, habitacion, precio))
    else:
        diccionario[fecha] = [(huesped, habitacion, precio)]

    return diccionario

print(f"Ej 2.33) {nueva_reserva(reservas, '2024-08-15', 'Carlos', 103, 200)}")


#2.34. Análisis de resultados de encuestas con diccionarios y arrays:
#Consigna: Una empresa realiza encuestas de satisfacción y registra las respuestas en un diccionario donde la clave es la pregunta y el valor es un array con las respuestas recibidas. Escribe una función que calcule la frecuencia de cada respuesta para cada pregunta y devuelva un diccionario con estos resultados.

encuestas = {
    "¿Cómo califica el servicio?": [5, 4, 5, 3, 5, 4],
    "¿Recomendaría nuestro producto?": [1, 1, 0, 1, 1, 0]
}

def frecuencia_encuestas(diccionario):
    resultados = {}
    for pregunta, respuestas in diccionario.items():
        frecuencias = {}
        for r in respuestas:
            if r in frecuencias:
                frecuencias[r] = frecuencias[r] + 1
            else:
                frecuencias[r] = 1
        resultados[pregunta] = frecuencias
    return resultados

print(f"Ej 2.34) {frecuencia_encuestas(encuestas)}")


#2.35. Optimización de rutas con arrays y tuplas:
#Consigna: Una empresa de logística necesita optimizar sus rutas de entrega. Cada ruta se representa como una tupla (origen, destino, distancia). Escribe una función que reciba una lista de rutas y un array con las distancias máximas permitidas para cada ruta. La función debe devolver las rutas que cumplen con las restricciones.

rutas = [("Madrid", "Barcelona", 620), ("Madrid", "Valencia", 350), ("Barcelona", "Valencia", 350)]
distancias_max = [600, 400, 500]

def optimizar_rutas(lista_rutas, lista_max):
    rutas_validas = []
    for ruta, limite in zip(lista_rutas, lista_max):
        origen, destino, distancia = ruta
        if distancia <= limite:
            rutas_validas.append(ruta)
    return rutas_validas

print(f"Ej 2.35) {optimizar_rutas(rutas, distancias_max)}")


#2.36. Gestión de inventarios en múltiples tiendas con diccionarios y **kwargs:
#Consigna: Escribe una función que gestione el inventario de una cadena de tiendas. La función debe recibir el nombre de la tienda, el producto y la cantidad a actualizar usando **kwargs. Debe manejar un diccionario donde la clave es el nombre de la tienda y el valor es otro diccionario con los productos y sus cantidades. La función debe actualizar el inventario y devolver el estado actual.

inventario = {
    "Tienda A": {"producto_1": 50, "producto_2": 30},
    "Tienda B": {"producto_1": 20, "producto_2": 40}
}

def actualizar_inventario(diccionario, tienda, **kwargs):
    if tienda in diccionario:
        for producto, cantidad in kwargs.items():
            if producto in diccionario[tienda]:
                diccionario[tienda][producto] = diccionario[tienda][producto] + cantidad
            else:
                diccionario[tienda][producto] = cantidad
    return diccionario

print(f"Ej 2.36) {actualizar_inventario(inventario, tienda='Tienda A', producto_1=10, producto_2=-5)}")


#2.37. Análisis de tendencias en redes sociales con arrays y tuplas:
#Consigna: Una empresa de marketing digital desea analizar las tendencias de hashtags en las redes sociales. Escribe una función que reciba un array de hashtags y una lista de tuplas donde cada tupla contiene un hashtag y su frecuencia de uso. La función debe devolver los hashtags que han sido mencionados más de una cierta cantidad de veces.

hashtags = ["#verano", "#moda", "#viajes", "#verano", "#moda", "#tecnologia"]
tendencias = [("#verano", 120), ("#moda", 80), ("#tecnologia", 150)]

def analizar_tendencias(lista_tendencias, limite):
    hashtags_destacados = []
    for tag, frecuencia in lista_tendencias:
        if frecuencia > limite:
            hashtags_destacados.append(tag)
    return hashtags_destacados

print(f"Ej 2.37) {analizar_tendencias(tendencias, 100)}")


#2.38. Administración de suscripciones con diccionarios, arrays, y **kwargs:
#Consigna: Escribe una función que gestione las suscripciones a un servicio en línea. La función debe recibir el nombre del usuario, el tipo de suscripción (mensual, anual), y cualquier otra opción adicional usando **kwargs. La función debe actualizar un diccionario que almacene el historial de suscripciones de los usuarios y devolver el estado actualizado.

suscripciones = {
    "Jose": ["mensual", "anual"],
    "Ana": ["mensual"]
}

def actualizar_suscripcion(diccionario, usuario, suscripcion, **kwargs):
    if usuario in diccionario:
        diccionario[usuario].append(suscripcion)
    else:
        diccionario[usuario] = [suscripcion]
    return diccionario

print(f"Ej 2.38) {actualizar_suscripcion(suscripciones, usuario='Luis', suscripcion='mensual', auto_renovacion=True)}")


#2.39. Simulación de mercado bursátil con arrays y tuplas:
#Consigna: Escribe una función que simule el comportamiento de acciones en un mercado bursátil. La función debe recibir un array con los precios diarios de una acción y una lista de tuplas donde cada tupla contiene un día y un precio de compra o venta. La función debe devolver el beneficio o pérdida total si las acciones se hubieran comprado y vendido en los días especificados.

precios_diarios = [100, 105, 102, 110, 108]
operaciones = [("compra", 0), ("venta", 3), ("compra", 2), ("venta", 4)]

def simular_mercado(precios, lista_operaciones):
    balance = 0
    for tipo, dia in lista_operaciones:
        precio_dia = precios[dia]
        if tipo == "compra":
            balance = balance - precio_dia
        elif tipo == "venta":
            balance = balance + precio_dia
    return balance

print(f"Ej 2.39) {simular_mercado(precios_diarios, operaciones)}")


#2.40. Análisis de rendimiento académico con diccionarios y arrays:
#Consigna: Una universidad lleva un registro de las calificaciones de los estudiantes en diferentes materias. Cada estudiante tiene un ID único y su información se almacena en un diccionario donde la clave es el ID y el valor es otro diccionario con las materias y sus respectivas calificaciones (arrays). Escribe una función que reciba este diccionario y devuelva un ranking de estudiantes basado en su promedio general.

estudiantes = {
    101: {"matemáticas": [85, 90, 78], "ciencias": [88, 85, 80]},
    102: {"matemáticas": [92, 88, 84], "ciencias": [75, 80, 85]},
    103: {"matemáticas": [78, 85, 88], "ciencias": [90, 95, 92]}
}

def ranking_estudiantes(diccionario):
    lista_promedios = []
    for id_estudiante, materias in diccionario.items():
        total_notas = 0
        cantidad_notas = 0
        for notas in materias.values():
            total_notas = total_notas + sum(notas)
            cantidad_notas = cantidad_notas + len(notas)

        promedio_general = total_notas / cantidad_notas
        lista_promedios.append((id_estudiante, promedio_general))

    lista_promedios.sort(key=lambda x: x[1], reverse=True)
    return lista_promedios

print(f"Ej 2.40) {ranking_estudiantes(estudiantes)}")