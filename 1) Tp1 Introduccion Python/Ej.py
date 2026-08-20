#2.15.	Manejo de parámetros variables con *args:
#Consigna: Escribe una función que reciba un número variable de notas de estudiantes y devuelva la nota promedio. Utiliza *args para recibir las notas.
#calcular_promedio(85, 90, 78, 92)

def calcular_promedio(*args):
    promedio = sum(args) / len(args)
    return promedio

print("El promedio es: " , calcular_promedio(85, 90, 78, 92))

#2.16.	Creación de un perfil de usuario con **kwargs:
#Consigna: Escribe una función que reciba datos de un usuario como nombre, edad, correo electrónico, y cualquier otro dato adicional usando **kwargs. La función debe devolver un diccionario con toda la información del usuario.
#(nombre="Luis", edad=25, email="juan@mail.com", ciudad="Mendoza")

def crear_usuario(**kwargs):
    print(kwargs)

crear_usuario(nombre="Luis", edad=25, email="juan@mail.com", ciudad="Mendoza")