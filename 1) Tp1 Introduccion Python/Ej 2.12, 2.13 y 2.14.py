#2.12.	Gestión de inventario con tuplas:
#Consigna: Una tienda tiene un inventario de productos, cada producto tiene un nombre, precio y cantidad disponible. Representa cada producto como una tupla (nombre, precio, cantidad). Escribe una función que reciba una lista de productos (tuplas) y devuelva el producto más caro.
#productos = [ ("laptop", 1200, 5), ("mouse", 25, 50), ("teclado", 100, 30) ]
from pip._internal.utils import retry

productos = [ ("laptop", 1200, 5), ("mouse", 25, 50), ("teclado", 100, 30) ]

def buscar_producto(lista):
    mas_caro = lista[0]
    for producto, precio, stock in lista:
        if precio > mas_caro[1]:
            mas_caro = (producto, precio, stock)

    return mas_caro

resultado = buscar_producto(productos)
print(f"El producto mas caro es: {resultado[0]}, con un precio de {resultado[1]}")
print()


#2.13.	Registro de estudiantes con diccionarios:
#: Una escuela lleva un registro de estudiantes donde la clave es el número de matrícula y el valor es un diccionario con nombre, edad y calificaciones en distintas materias. Escribe una función que reciba el registro de estudiantes y devuelva el promedio de calificaciones de un estudiante dado su número de matrícula.
# estudiantes = {
    #101: {"nombre": "Ana", "edad": 16, "calificaciones": {"matemáticas": 85, "ciencias": 90}},
    #102: {"nombre": "Luis", "edad": 17, "calificaciones": {"matemáticas": 78, "ciencias": 88}}
# }

datos_estudiantes = {
    #101 es la clave, el resto es el valor, que a su vez es un diccionario
    101 : {"nombre": "Ana",
           "edad": 16,
           "calificaciones": {"matematicas" : 85, "ciencias" : 90}
           }
    ,
    102 : {"nombre": "Luis",
           "edad": 17,
           "calificaciones": {"matematicas" : 78, "ciencias" : 88}
           }
}

def calculo_Promedio(legajo ,diccionario_alumnos):
    alumno = diccionario_alumnos[legajo]
    promedio_notas = (alumno["calificaciones"]["matematicas"] + alumno["calificaciones"]["ciencias"]) / 2
    return promedio_notas

promedio = print ("El promedio del alumno de legajo 101 es" , calculo_Promedio(101, datos_estudiantes))

#2.14.	Análisis de datos meteorológicos con arrays:
#Consigna: Un meteorólogo registra las temperaturas diarias durante un mes y las almacena en un array. Escribe una función que reciba este array y devuelva la temperatura media del mes, la máxima y la mínima.
#temperaturas = [22.5, 23.0, 21.0, 19.5, 25.0, 26.5, 24.0]

temperaturas = [22.5, 23.0, 21.0, 19.5, 25.0, 26.5, 24.0]

def analizador_temperatura(lista):
    cont = 0.0;
    for temp in lista:
        cont = cont + temp

    promedio_temperatura = round((cont / len(lista)), 2)
    return promedio_temperatura

print("El promedio de temperatura fue de " , analizador_temperatura(temperaturas) , " grados")