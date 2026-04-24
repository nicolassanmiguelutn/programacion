#1 Crear una función que le solicite al usuario el ingreso de un número entero y lo retorne.
#2 Crear una función que le solicite al usuario el ingreso de un número flotante y lo retorne.
#3 Crear una función que le solicite al usuario el ingreso de una cadena y la retorne. 
#4 Escribir una función que calcule el área de un rectángulo. La función recibe la base y la altura y retorna el área. 
#5 Escribe una función que calcule el área de un círculo. La función debe recibir el radio como parámetro y devolver el área.
#6 Crea una función que verifique si un número dado es par o impar. La función debe imprimir un mensaje indicando si el número es par o impar.
#7 Crea una función que verifique si un número dado es par o impar. La función retorna True si el número es par, False en caso contrario.
#8 Define una función que encuentre el máximo de tres números. La función debe aceptar tres argumentos y devolver el número más grande.
#9 Diseña una función que calcule la potencia de un número. La función debe recibir la base y el exponente como argumentos y devolver el resultado.
#10 Crear una función que reciba un número y retorne True si el número es primo, False en caso contrario.
#11 Crear una función que (utilizando el algoritmo del ejercicio de la guia de for), muestre todos los números primos comprendidos entre entre la unidad y un número ingresado como parámetro. La función retorna la cantidad de números primos encontrados. Modularizar todo lo posible.
#12 Crear una función que imprima la tabla de multiplicar de un número recibido como parámetro. La función debe aceptar parámetros opcionales (inicio y fin) para definir el rango de multiplicación. Por defecto es del 1 al 10.
#13 Especializar las funciones del punto 1, 2 y 3 para hacerlas reutilizables. Agregar validaciones.

# 1
# def solicitar_numero():
#     numero_ingresado = int(input("Ingrese un número: "))
#     return numero_ingresado

# numero_ingresado = solicitar_numero()
# print(numero_ingresado)

# 2
# def solicitar_numero():
#     numero_ingresado = float(input("Ingrese un número: "))
#     return numero_ingresado

# print(f"El numero ingresado es {solicitar_numero()}")

# 3
# def solicitar_texto():
#     texto_ingresado = input("Ingrese un texto: ")
#     return texto_ingresado

# print(f"El texto ingresado es {solicitar_texto()}")

# 4
# def calcular_area(base : float, altura : float):
#     area = base * altura
#     return area

# base = float(input("Ingrese la base: "))
# altura = float(input("Ingrese la altura: "))

# print(f"El área del triangulo es: {calcular_area(base, altura)}")

# 5
# pi = 3.1416
# def calcular_radio(radio : float):
#     area = pi * (radio ** 2)
#     return area


# radio = float(input("Ingrese el radio de un círculo: "))

# print(f"El area de ese círculo es {calcular_radio(radio)}")

# 6
# def verificador_par(numero_dado : int):
#     if numero_dado % 2 == 0:
#         es_par = "si"
#     else:
#         es_par = "no"
#     return es_par

# numero_dado = int(input("Ingrese un número: "))

# print(f"El numero que usted ha ingresado es: {numero_dado}, es par? {verificador_par(numero_dado)}")

# 7
# def verificador_par(numero_dado : int):
#     if numero_dado % 2 == 0:
#         return True
#     else:
#         return False

# numero_dado = int(input("Ingrese un número: "))

# if verificador_par(numero_dado) == True:
#     print(f"El numero que usted ha ingresado es: {numero_dado}, es un numero par.")
# else:
#     print(f"El numero que usted ha ingresado es: {numero_dado}, es un numero impar.")

#8
# def maximo_3_calcular(numero1 : int, numero2 : int, numero3 : int):
#     numero_mayor = 0
#     if numero1 > numero_mayor:
#         numero_mayor = numero1
#     elif numero2 > numero_mayor:
#         numero_mayor = numero2
#     else:
#         numero_mayor = numero3
#     return numero_mayor


# numero1 = int(input("Ingrese el primer numero: "))
# numero2 = int(input("Ingrese el segundo numero: "))
# numero3 = int(input("Ingrese el tercer numero: "))

# print(f"De esos tres números que usted ha voluntariamente digitado, el mayor es {maximo_3_calcular(numero1, numero2, numero3)}")

# 9
# def calcular_potencia(base : int, potencia : int):
#     resultado = base**potencia
#     return resultado

# base = int(input("Ingrese la base: "))
# potencia = int(input("Ingrese la potencia: "))

# print(f"La potencia de la base es {calcular_potencia(base, potencia)}")