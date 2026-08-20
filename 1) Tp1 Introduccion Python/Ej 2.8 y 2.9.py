#2.8.	Convierte el valor de num1 (num1=35) en un int e imprime el tipo de dato que resulta

num1 = 35.1 #si es 35 ya lo toma como int
num1 = int(num1)
print(type(num1))

#2.9.	Necesitamos imprimir el nombre y número de asociado dentro de la siguiente frase:
#"Estimado/a (nombre_asociado), su número de asociado es: (numero_asociado)”

nombre = "Pedro"
nroAsociado = 1111

print(f"Estimado {nombre}, su número de asociado es: {nroAsociado}")