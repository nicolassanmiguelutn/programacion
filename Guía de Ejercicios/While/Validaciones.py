

# 1 Pedir el ingreso de una clave. Validar que el ingreso del usuario sea correcto. Tendrá intentos indeterminados.
# 2 Pedir el ingreso de una clave. Validar que el ingreso del usuario sea correcto. Solo tendrá 3 intentos.
# 3 Pedir al usuario el ingreso de una nota. La misma debe estar comprendida entre 1 y 10 inclusive.
# 4 solicitarle al usuario el ingreso de un color. Validar que el mismo sea Rojo, Verde o Azul.

# 1
# clave = 1234
# clave_ingresada = int(input("Ingrese su clave: "))
# while clave_ingresada != clave:
#     clave_ingresada = int(input("Error: Clave incorrecta. Ingrese su clave: "))

# print("nasheeeee")

# 2
# intentos = 3
# clave = 1234

# clave_ingresada = int(input("Ingrese su clave: "))

# while clave_ingresada != clave:
#     clave_ingresada = int(input(f"Error: Clave incorrecta. Ingrese su clave, te quedan {intentos} intentos: "))
#     intentos -= 1
#     if intentos == 0:
#         print("Se te acabaron los intentos.")
#         break

# if clave_ingresada == 1234:
#     print("nasheeeeee")

# 3
# nota = int(input("Ingrese una nota entre 1 y 10: "))

# while nota < 1 or nota > 10:
#     nota = int(input("Esa nota no es correcta. Ingrese una nota entre 1 y 10: "))
# print(f"Su nota ingresada es {nota}")

# 4
# color = input("Ingrese un color (rojo, verde o azul): ")

# while color != "rojo" and color != "verde" and color != "azul":
#     color = input("Ese color es inaceptable, ingrese otro: ")
# print(f"Muy bien, su color es {color}.")

# Integrador
apellido = input("Ingrese su apellido: ")

edad = int(input("Ingrese su edad, tiene que ser entre 18 y 90 años inclusive: "))

while edad < 18 or edad > 90:
    edad = int(input("ERROR: Edad no valida. Ingrese su edad, tiene que ser entre 18 y 90 años inclusive: "))
    
estado_civil = input("Ingrese su estado civil: Casado, Soltero o Viudo: ")

while estado_civil != "Casado" and estado_civil != "Soltero" and estado_civil != "Viudo":
    estado_civil = input("ERROR: Ingrese su estado civil: Casado, Soltero o Viudo: ")

legajo = int(input("Ingrese su número de legajo, 4 cifras, sin ceros a la izquierda: "))

while legajo < 1000 or legajo > 9999:
    legajo = int(input("ERROR: Ingrese su número de legajo, 4 cifras, sin ceros a la izquierda: "))

print(f"Tienes {edad} años, tu estado civil es {estado_civil} y tu número de legajo es {legajo}")