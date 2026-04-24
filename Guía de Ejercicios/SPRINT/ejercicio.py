arma_equipada1 = ""
arma_equipada2 = ""
modulo = ""

numero1 = float(input('"Ingrese su primer numero: '))
numero2 = float(input('"Ingrese su segundo numero: '))
numero3 = float(input('"Ingrese su tercer numero: '))
numero4 = float(input('"Ingrese su cuarto numero: '))
numero5 = float(input('"Ingrese su quinto numero: '))

#Inicio
nombre = input("Ingrese el nombre de su robot: ")
frase_victoria = input("Ingrese la frase de victoria de su robot: ")

while True:
    tamanio_robot = int(input('Ingrese el tamaño del robot: \n1. Pequeño\n2. Mediano\n3. Grande\nIngrese su opcion: '))
    match tamanio_robot:
        case 1:
            tamanio_robot = "pequeño"
            break
        case 2:
            tamanio_robot = "mediano"
            break
        case 3:
            tamanio_robot = "grande"
            break
        case _:
            print("No ingreso una opcion valida!")

#Hangar
print("-----------------------ARMERÍA🛠️-----------------------")
elegido = input("Elija una opción")

#Batalla

#Armas y módulos
arma1 = "Propulsor Electromagnético marca I "
danio_arma1 = 150
usos_arma1 = "Infinitos"

arma2 = "Rifle de Halcón Eléctirco marca I"
danio_arma2 = 370
usos_arma2 = 1

arma3 = "Lanzacohetes marca I"
danio_arma3 = 230
usos_arma3 = 2