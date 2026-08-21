#2.15.	Manejo de parámetros variables con *args:
#Consigna: Escribe una función que reciba un número variable de notas de estudiantes y devuelva la nota promedio. Utiliza *args para recibir las notas.
#calcular_promedio(85, 90, 78, 92)

def calcular_promedio(*args):
    promedio = sum(args) / len(args)
    return promedio

print("Ej 2.15) El promedio es: " , calcular_promedio(85, 90, 78, 92))

#2.16.	Creación de un perfil de usuario con **kwargs:
#Consigna: Escribe una función que reciba datos de un usuario como nombre, edad, correo electrónico, y cualquier otro dato adicional usando **kwargs. La función debe devolver un diccionario con toda la información del usuario.
#(nombre="Luis", edad=25, email="juan@mail.com", ciudad="Mendoza")

def crear_usuario(**kwargs):
    print(f"Ej 2.16) {kwargs}")

crear_usuario(nombre="Luis", edad=25, email="juan@mail.com", ciudad="Mendoza")

#2.17.	Administración de empleados con tuplas y diccionarios:
#Consigna: Una empresa quiere administrar la información de sus empleados, donde cada empleado se representa como una tupla (nombre, edad, salario). Escribe una función que reciba un diccionario donde la clave es el ID del empleado y el valor es la tupla con su información. La función debe devolver un diccionario con los empleados que ganan más de un salario dado.

empleados = {
    1: ("Ana", 30, 3000),
    2: ("Luis", 25, 2500),
    3: ("María", 35, 4000)
}

def filtro_sueldos(empleados, salario_limite):
    diccionario_nuevo = {}

    for id, datos in empleados.items():
        if datos[2] > salario_limite:
            diccionario_nuevo[id] = datos

    return diccionario_nuevo

print (f"Ej 2.17) Lista de filtrados: {filtro_sueldos(empleados, 2700)}")

#2.18.	Procesamiento de ventas con arrays:
#Consigna: Una tienda quiere procesar sus ventas diarias almacenadas en un array. Escribe una función que reciba el array de ventas diarias y devuelva el total de ventas y el promedio de ventas por día.

ventas_diarias = [200, 450, 300, 400, 350, 500, 600]

def calculoVentas(array):
    suma = sum(array)
    promedio = suma / len(array)

    print(f"Ej 2.18) La suma de las ventas es de: ${suma} y el promedio es: ${promedio}")

calculoVentas(ventas_diarias)


#2.19.	Análisis de resultados deportivos con diccionarios:
#Consigna: Un club deportivo registra los resultados de sus partidos en un diccionario donde la clave es el nombre del equipo rival y el valor es una tupla con los goles anotados y recibidos. Escribe una función que calcule el total de goles anotados y recibidos en la temporada.

resultados = {
    "Equipo A": (3, 2),
    "Equipo B": (1, 1),
    "Equipo C": (4, 0)
}

def calculoGoles(tabla):
    goles_hechos = 0
    goles_recibidos = 0
    for id, goles in tabla.items():
        goles_hechos = goles_hechos + goles[0]
        goles_recibidos = goles_recibidos + goles[1]

    print(f"Ej 2.19) Esta temporada se hicieron {goles_hechos} goles y se recibieron {goles_recibidos}")

calculoGoles(resultados)

#2.20.	Configuración de una aplicación con **kwargs:
#Consigna: Escribe una función que reciba configuraciones opcionales para una aplicación como modo oscuro, idioma, notificaciones, etc., usando **kwargs. La función debe devolver un diccionario con las configuraciones aplicadas.
#configurar_app(modo_oscuro=True, idioma="es", notificaciones=False)

def configurar_app(**kwargs):
    print(f"Ej 2.20) {kwargs}")

configurar_app(modo_oscuro=True, idioma="es", notificaciones=False)

#2.21.	Ordenamiento de datos con tuplas:
#Consigna: Escribe una función que reciba una lista de tuplas donde cada tupla contiene un nombre y una puntuación. La función debe devolver la lista ordenada por puntuación de mayor a menor.

puntuaciones = [("Ana", 85), ("Luis", 90), ("María", 78)]

def orden_lista(lista):
    lista.sort(key = lambda lista : lista[1], reverse = True)
    return lista

print(f"Ej 2.21) Lista ordenada: {orden_lista(puntuaciones)}")

#2.22.	Planificación de viajes con tuplas y diccionarios:
#Consigna: Una agencia de viajes tiene diferentes paquetes turísticos, cada uno representado como una tupla (destino, precio, duración en días). Escribe una función que reciba una lista de estos paquetes y devuelva un diccionario con los destinos como claves y el precio total (precio por día * duración) como valor.

paquetes = [
    ("Paris", 200, 5),
    ("Roma", 150, 4),
    ("Londres", 180, 3)
]

def precioPaquete(paquete):
    paquete_final = {}
    for elementos in paquete:
        precio = elementos[1] * elementos[2]
        paquete_final[elementos[0]] = precio

    return paquete_final

print(f"Ej 2.22) Precios finales: {precioPaquete(paquetes)}")