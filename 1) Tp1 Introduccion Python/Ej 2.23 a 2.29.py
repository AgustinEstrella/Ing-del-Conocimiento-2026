#2.23.	Gestión de inventario con arrays:
#Consigna: Una tienda maneja su inventario de productos en un array donde cada índice representa un producto específico y su valor es la cantidad disponible. Escribe una función que reciba el array de inventario y un número de productos vendidos (otro array) y devuelva el inventario actualizado.
from operator import index

inventario = [50, 30, 20, 10]
ventas = [5, 10, 5, 2]

def actualizacion_inventario(inventario, ventas):
    inventario_actualizado = [inventario - ventas for inventario, ventas in zip(inventario, ventas)]
    return inventario_actualizado

print(f"Ej 2.23) {actualizacion_inventario(inventario, ventas)}")

#2.24.	Organización de eventos con *args:
#Consigna: Escribe una función que reciba un número variable de nombres de eventos y los imprima en un formato de lista numerada. Utiliza *args para recibir los nombres de los eventos.

def organizar_eventos(*args):
    for cant, args in enumerate(args, start=1):
        print(f"Evento {cant}: {args}")

organizar_eventos("Concierto", "Exposición de arte", "Conferencia")

#2.25.	Análisis financiero con **kwargs:
#Consigna: Escribe una función que reciba diferentes tipos de ingresos y gastos como **kwargs y calcule el balance final. La función debe manejar ingresos como positivos y gastos como negativos.

def analizar_finanzas(**kwargs):
    monto_total = 0
    for concepto, precio in kwargs.items():
        monto_total += precio

    return monto_total

print(f"Ej 2.25) {analizar_finanzas(sueldo=2000, renta=-800, transporte=-150, comida=-300, freelance=500)}")


#2.26.	Registro de empleados con tuplas y **kwargs:
#Consigna: Escribe una función que reciba el nombre, edad, y salario de un empleado como parámetros obligatorios, y otros datos como dirección, número de teléfono, etc., como **kwargs. La función debe devolver un diccionario con toda la información del empleado.

def registro_empleado(nombre, edad, salario, **kwargs):
    empleado = {
        "nombre" : nombre,
        "edad" : edad,
        "salario" : salario
    }

    for clave, valor in kwargs.items():
        empleado[clave] = valor

    return empleado

print(f"Ej 2.26) {registro_empleado("Ana", 30, 3000, direccion="Calle Falsa 123", telefono="123456789")}")

#2.27.	Estadísticas de ventas con arrays:
#Consigna: Escribe una función que reciba un array con las ventas de cada mes y devuelva un diccionario con el total de ventas, el promedio mensual, y el mes con mayores ventas.

ventas_mensuales = [2000, 2500, 3000, 2800, 3500, 4000, 4200, 3800, 3600, 3900, 4100, 4500]

def analisis_mensual(lista):
    total_ventas = sum(lista)
    promedio_mensual = total_ventas / len(lista)
    mayor_venta = max(lista)
    mejor_mes = lista.index(mayor_venta) + 1

    diccionario_mensual = {
        "Ventas" : total_ventas,
        "Promedio" : promedio_mensual,
        "Mes con mas ventas" : mejor_mes
    }

    return diccionario_mensual

print(f"Ej 2.27) {analisis_mensual(ventas_mensuales)}")

#2.28.	Organización de una biblioteca con diccionarios:
#Consigna: Una biblioteca registra sus libros en un diccionario donde la clave es el título del libro y el valor es otro diccionario con la información del autor, año de publicación, y género. Escribe una función que reciba este diccionario y devuelva una lista de todos los libros publicados después del año 2000.

biblioteca = {
    "El señor de los anillos": {"autor": "J.R.R. Tolkien", "año": 1954, "género": "Fantasía"},
    "Cien años de soledad": {"autor": "Gabriel García Márquez", "año": 1967, "género": "Realismo mágico"},
    "El código Da Vinci": {"autor": "Dan Brown", "año": 2003, "género": "Suspenso"}
}

def filtrado_anio(diccionario):
    nueva_lista = []
    for clave, dato in diccionario.items():
        if dato["año"] > 2000:
            nueva_lista.append((clave,dato))

    return nueva_lista

print(f"Ej 2.28) {filtrado_anio(biblioteca)}")

#2.29.	Registro de notas con tuplas y arrays:
#Consigna: Escribe una función que reciba una lista de tuplas donde cada tupla contiene el nombre de un estudiante y sus calificaciones en un array. La función debe devolver un diccionario con el nombre del estudiante como clave y su promedio de calificaciones como valor.

notas_estudiantes = [
    ("Ana", [85, 90, 78]),
    ("Luis", [88, 92, 80]),
    ("María", [75, 85, 70])
]

def analizador_alumnos(estudiante):
    diccionario_alumnos = {}
    for nombre, notas in estudiante:
        promedio = sum(notas) / len(notas)
        diccionario_alumnos[nombre] = promedio

    return diccionario_alumnos

print(f"Ej 2.29) {analizador_alumnos(notas_estudiantes)}")