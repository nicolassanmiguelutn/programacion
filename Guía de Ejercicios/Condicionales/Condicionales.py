# if else elif
# 1

altura = int(input("Ingrese su altura en centímetros: "))
pos = "A definir"
while not altura.isdigit():
    print("Error ❌, tiene que ser un número.")

if altura < 160:
    pos = "Base"
elif altura <= 179:
    pos = "Escolta"
elif altura <= 199:
    pos = "Alero"
else:
    pos = "Ala-Pívot o Pivot"

print(f"Su posición es: {pos}")
#ez

# 2

nota = int(input("Ingrese su nota: "))
estado = "Ninguno"

while nota < 0 or nota > 10 or not nota.isdigit():
    print("Error ❌, tiene que ser un número entre 0 y 10.")

if nota >= 6:
    estado = "Promoción Directa"
elif nota >= 4:
    estado = "Aprobado"
else:
    estado = "Desaprobado"

print(f"Su estado final es: {estado}")