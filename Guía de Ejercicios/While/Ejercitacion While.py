# 1 Mostrar 10 repeticiones de números ascendentes desde el 1 al 10.
# 2 Mostrar 10 repeticiones de números descendentes desde el 10 al 1.
# 3 Mostrar la suma de los números desde el 1 hasta el 10.
# 4 Mostrar la suma de los números pares desde el 1 hasta el 10.
# 5 Solicitar el ingreso de 5 números, calcular la suma de los números ingresados y el promedio. Mostrar la suma y el promedio por pantalla.
# 6 Solicitar al usuario que ingrese números (hasta que no quiera ingresar más). Calcular la suma de los números ingresados y el promedio de los mismos.
# 7 Solicitar al usuario que ingrese números (hasta que no quiera ingresar más). Calcular la suma de los números positivos y el producto de los negativos.
# 8 Ingresar 10 números enteros. Determinar el máximo y el mínimo.
# 9 Solicitar al usuario que ingrese como mínimo 5 números. Calcular la suma de los números ingresados y el promedio de los mismos.
# 10 Solicitar al usuario que ingrese 5 números como mínimo y como máximo 10. Calcular la suma de los números ingresados y el promedio de los mismos.

# Integrador
# Realizar un programa que permita que el usuario ingrese todos los números que desee. Una vez finalizada la carga determinar:
# La suma acumulada de los números negativos.
# La suma acumulada de los números positivos.
# La cantidad de números negativos ingresados.
# El promedio de los números positivos.
# El número positivo más grande.
# El porcentaje de números negativos ingresados, respecto del total de ingresos.


# 1
# contador = 1
# while contador <= 10:
#     print(contador)
#     contador += 1

# 2
# contador = 10
# while contador >= 1:
#     print(contador)
#     contador -= 1

# 3
# contador = 1
# suma = 0
# while contador <= 10:
#     suma += contador
#     contador += 1
# print("La suma de los números del 1 al 10 es:", suma)

# 4
# contador = 1
# suma_pares = 0
# while contador <= 10:
#     if contador % 2 == 0:
#         suma_pares += contador
#     contador += 1
# print("La suma de los números pares del 1 al 10 es:", suma_pares)

# 5
# contador = 1
# suma = 0

# while contador <= 5:
#     numero = int(input(f"Ingrese el número {contador}: "))
#     suma += numero
#     contador += 1

# contador -= 1
# promedio = suma / contador

# print(f"La suma de todos los números ingresados es {suma}, y el promedio es {promedio}.")

# 6
# suma = 0
# contador = 0
# ganas = True

# while ganas == True:
#     numero = int(input("Ingrese un número: "))
#     suma += numero
#     contador += 1
#     pregunta = input("Seguir ingresando números? S/N: ")
#     if pregunta == "S":
#         ganas = True
#     else:
#         ganas = False

# promedio = suma / contador

# print(f"La suma de todos los numeros ingresados es {suma} y el promedio es {promedio}")

#7
# suma_positivos = 0
# producto_negativos = 1

# while True:
#     numero = int(input("Ingrese un número: "))
#     if numero < 0:
#         producto_negativos *= numero
#     else:
#         suma_positivos += numero
#     pregunta = input("Seguir ingresando números? S/N: ")
#     if pregunta == "S":
#         pass
#     else:
#         break
# print(f"La suma de todos los números positivos es {suma_positivos}, y el producto de todos los números negativos es {producto_negativos}.")

#8
# numero_maximo = 0
# numero_minimo = 0
# bandera_maximo = True
# bandera_minimo = True

# contador = 1
# while contador < 11:
#     numero = int(input(f"Ingrese el número N°{contador}: "))
#     if bandera_maximo == True or numero > numero_maximo:
#         numero_maximo = numero
#         bandera_maximo = False
#     elif bandera_minimo == True or numero < numero_minimo:
#         numero_minimo = numero
#         bandera_minimo = False
#     contador += 1

# print(f"El número más alto es {numero_maximo} y el más bajo {numero_minimo}.")

# 9
# suma = 0
# contador = 0

# while True:
#     numero = int(input("Ingrese un número: "))
#     contador += 1
#     suma += numero
#     if contador < 5:
#         pass
#     else:
#         pregunta = input("Seguir ingresando números? S/N: ")
#         if pregunta == "S":
#             pass
#         else:
#             break

# promedio = suma / contador
# print(f"La suma de todos esos números es {suma} y su promedio {promedio}.")

# 10
# suma = 0
# contador = 0

# while True:
#     numero = int(input("Ingrese un número: "))
#     contador += 1
#     suma += numero
#     if contador < 5:
#         pass
#     elif contador < 10:
#         pregunta = input("Seguir ingresando números? S/N: ")
#         if pregunta == "S":
#             pass
#         else:
#             break
#     else:
#         print("No puedes ingresar más números.")
#         break

# promedio = suma / contador
# print(f"La suma de todos los números es {suma} y su promedio {promedio}.")

# Integrador
# suma_pos = 0
# suma_neg = 0
# cant_pos = 0
# cant_neg = 0
# max_pos = 0
# contador = 1
# bandera_pos = True

# while True:
#     numero = int(input(f"Ingrese el número N°{contador}: "))
#     contador += 1
#     if numero >= 0:
#         suma_pos += numero
#         cant_pos += 1
#         if bandera_pos == True or numero > max_pos:
#             max_pos = numero
#             bandera_pos == False
#         else:
#             pass
#     else:
#         suma_neg += numero
#         cant_neg += 1
#     pregunta = input("Seguir ingresando números? S/N: ")
#     if pregunta == "S":
#         pass
#     else:
#         break

# contador -= 1
# promedio_pos = suma_pos / cant_pos
# porcentaje_neg = cant_neg / contador * 100

# print("De todos los números que ingresó: ")
# print(f"{max_pos} fue el número más alto.")
# print(f"{suma_pos} es la suma de todos los números positivos.")
# print(f"{cant_neg} eran números negativos.")
# print(f"{promedio_pos} es el promedio de todos los números positivos.")
# print(f"Y el {porcentaje_neg}% de los {contador} números que ingresó eran negativos.")

# Desafío

empleados_25_50_IOT_IA = 0
empleados_33_40_noIA = 0
edad_empleado_anciano = 0
nombre_empleado_anciano = ""
tecnologia_empleado_anciano = ""
bandera_empleado_anciano = True
empleados = 1

while empleados < 11:
    print(f"--------------------------------Empleado N°{empleados}--------------------------------")
    nombre = input("Ingrese el nombre del empleado: ")
    edad = int(input("Ingrese la edad del empleado: "))
    while edad >= 18:
        empleados += 1
        genero = input("Ingrese el género del empleado (Masculino (M), Femenino (F) u Otro (X)): ")
        while genero != "M" and genero != "F" and genero != "X":
            genero = input(f"{genero} no es válido. Ingrese el género del empleado (Masculino (M), Femenino (F) u Otro (X)): ")
        tecnologia_votada = input("Ingrese la tecnología votada del empleado (IA, RV/VA, IOT): ")
        while tecnologia_votada != "IA" and tecnologia_votada != "RV/VA" and tecnologia_votada != "IOT":
            tecnologia_votada = input(f"{tecnologia_votada} no es válido. Ingrese la tecnología votada del empleado (IA, RV/VA, IOT): ")
        if bandera_empleado_anciano == True or edad > edad_empleado_anciano:
            edad_empleado_anciano = edad
            nombre_empleado_anciano = nombre
            tecnologia_empleado_anciano = tecnologia_votada
            bandera_empleado_anciano = False
        else:
            pass
        if genero == "M" and (tecnologia_votada == "IA" or tecnologia_votada == "IOT") and (edad >= 25 and edad <= 50):
            empleados_25_50_IOT_IA += 1
        elif genero != "F"  and (tecnologia_votada != "IA") and (edad > 33 and edad < 40):
            empleados_33_40_noIA += 1
        break
    else:
        print ("El voto de este empleado no cuenta; es menor de edad.")

porcentaje_empleados_33_40_noIA = empleados_33_40_noIA / empleados * 100
print("------------------------------------Detalles generales-------------------------------------")
print(f"De los 10 empleados que usted ingresó:")
print(f"{empleados_25_50_IOT_IA} tienen entre 25 y 50 años inclusive, son másculinos y votaron por IOT o IA.")
print(f"El {porcentaje_empleados_33_40_noIA}% de los empleados que no sean femeninos tienen entre 33 y 40 años y no votaron por IA.")
print("-----------------------Detalles del empleado más viejo-----------------------")
print(f"Nombre: {nombre_empleado_anciano}")
print(f"Tecnología votada: {tecnologia_empleado_anciano}")