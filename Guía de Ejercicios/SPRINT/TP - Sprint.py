# Sistema de recomendacion laboral

# STR: Nombre, Apellido
# INT: Edad, TrabajoEquipo, Tecnica, DNI
# Categoricas: NivelIngles, area_trabajoTrabajo, ExperienciaLaboral, ModalidadTrabajo, DisponibilidadTrabajo

# Para comenzar con la recomendacion es excluyente tener 18 años o mas
barra_arriba= '◸                                                    ◹\n'
barra_abajo = '\n◺                                                    ◿'

print(f"{barra_arriba} 📋Bienvenidos al Sistema de Recomendación Laboral📋{barra_abajo}")

sueldo_maximo_a_pagar = 0
sueldo_pretendido = 0
primera_instancia = False
experiencia_laboral = 0
compatibilidad_sueldo = False
cantidad_cursos = 0
cantidad_proyectos = 0
disponibilidad_trabajo = ""

while True:
    print(f"{barra_arriba}     Toma de los primeros datos para comenzar! ⌨️{barra_abajo}")
    nombre_usuario = input("👤 » Ingrese su nombre: ")
    apellido_usuario = input("👤 » Ingrese su apellido: ")
    dni = input('🪪 » Ingrese su numero de DNI: ')
    edad_usuario = int(input("⌛ » Ingrese su edad: "))
    
    if edad_usuario >= 18:
        primera_instancia = True
        experiencia_laboral = int(input("🏢 » Ingrese sus años de experiencia laboral (si no tiene ingrese 0): "))
        
        if experiencia_laboral <= 1:
            sueldo_maximo_a_pagar = 700000
            break
        elif experiencia_laboral >= 2 and experiencia_laboral <= 4:
            sueldo_maximo_a_pagar = 900000
            break
        elif  experiencia_laboral >= 5 and experiencia_laboral <= 6:
            sueldo_maximo_a_pagar = 1300000
            break
        elif experiencia_laboral >= 7:
            sueldo_maximo_a_pagar = 1700000

    # Si el empleado es mayor a 18 años se cumple la condicion excluyente y pasa la primera instancia. Se rompe el primer while  
    else:
        print(f"{barra_arriba}          ❌ Usted no se puede postular ❌{barra_abajo}")


# Si la primera instancia es verdadera se ejecutan las demas variables
if primera_instancia == True:
        # Pregunta y comparacion del sueldo en base al sueldo maximo
        sueldo_pretendido = int(input("💵 » Ingrese su sueldo pretendido: "))
        
        if sueldo_pretendido <= sueldo_maximo_a_pagar:
            compatibilidad_sueldo = True

        else:
            print(f"{barra_arriba}             ⚠️ Diferencia en sueldos ⚠️{barra_abajo}")
        
        # Pregunta y guarda el nivel de ingles 
        nivel_ingles = int(input("\n• 0. No tengo nivel\n• 1. A1\n• 2. A2\n• 3. B1\n• 4. B2\n• 5. C1\n• 6. C2\n🗣️ » Ingrese su nivel de inglés: "))
        while not (nivel_ingles >= 1 and nivel_ingles <= 6):
            nivel_ingles = int(input("❌ Valor no valido ❌\n🗣️ » Ingrese su nivel de inglés: "))
        
        # Si el nivel de ingles es menor a B1 Se guarda una variable de recomendacion que se mostrara al final del codigo
        if not nivel_ingles > 2:
            mensaje_ingles = "⚠️ Debes mejorar tu inglés."
            recomendacion_ingles = True
        # Si el nivel es mayor o igual a B1 se aplica una bonificacion en el monto maximo disponible a pagar
        else:
            sueldo_maximo_a_pagar += 20000

        # Se cambia el valor de entero a string para utilizarlo en una cadena de texto mas adelante
        if nivel_ingles == 0:
            nivel_ingles = "Sin nivel de ingles"
        
        elif nivel_ingles == 1:
            nivel_ingles = "A1"
        
        elif nivel_ingles == 2:
            nivel_ingles = "A2"

        elif nivel_ingles == 3:
            nivel_ingles = "B1"

        elif nivel_ingles == 4:
            nivel_ingles = "B2"
            sueldo_maximo_a_pagar += 10000

        elif nivel_ingles == 5:
            nivel_ingles = "C1"
            sueldo_maximo_a_pagar += 20000

        else:
            nivel_ingles = "C2"
            sueldo_maximo_a_pagar += 30000

        # Se solicita la cantidad de cursos realizados
        cantidad_cursos = int(input("📖 » Ingrese la cantidad de cursos que realizo: "))
        while cantidad_cursos < 0:
            cantidad_cursos = int(input(f"[{cantidad_cursos}] ❌ Cantidad no válida ❌. 📖 » Ingrese la cantidad de cursos que realizo: "))

        # Se solicita cantidad de proyectos
        cantidad_proyectos = int(input("📊 » Ingrese la cantidad de proyectos que realizo: "))
        while cantidad_proyectos < 0:
            cantidad_proyectos = int(input("f[{cantidad_proyectos}] ❌ Cantidad no válida ❌. 📊 » Ingrese la cantidad de proyectos que realizo: "))

        # Pregunta y guarda la disponibilidad [Full Time/ Part Time]
        disponibilidad_trabajo = input("\n[🕧 Full Time / 🕒 Part Time]\n» Ingrese su disponibilidad de trabajo: ")
        while disponibilidad_trabajo != "Full Time" and disponibilidad_trabajo != "Part Time":
            disponibilidad_trabajo = input(f"[{disponibilidad_trabajo}] ❌ Disponibilidad no valida ❌. Ingrese Full Time o Part Time.\n» Ingrese su disponibilidad de trabajo: ")

        # Pregunta y guarda la modalidad de trabajo [Remoto / Presencial]
        modalidad_trabajo = input("\n[💻 Remoto / 💼 Presencial]\n» Ingrese su modalidad de trabajo: ")
        while modalidad_trabajo != "Remoto" and modalidad_trabajo != "Presencial":
            modalidad_trabajo = input(f"[{modalidad_trabajo}] ❌ Modalidad de trabajo no valida ❌. Ingrese Remoto o Presencial\n» Ingrese su modalidad de trabajo: ")

        # Pregunta y guarda el rubro laboral [IT / Administracion / Atencion al cliente]
        area_trabajo = input("-----area_trabajoS-----\n• Backend\n• Frontend\n• Data\n• Soporte\n💼 » Ingrese su area_trabajo: ")
        while not (area_trabajo=="Backend" or area_trabajo=="Frontend" or area_trabajo=="Data" or area_trabajo=="Soporte"):
            area_trabajo = input(f"[{area_trabajo}] ❌ area_trabajo de trabajo no valida ❌. Elige entre las opciones disponibles\n💼 » Ingrese su area_trabajo de trabajo: ")

        # Pregunta y guarda la tecnica del empleado con la tecnologia
        tecnica_empleado = int(input("[1 al 10]\n💻 » Ingrese la tecnica del empleado con la tecnologia: "))
        while tecnica_empleado < 1 or tecnica_empleado > 10:
            tecnica_empleado = int(input(f"[{tecnica_empleado}] ❌ Rango de tecnica erroneo ❌\n💻 » Ingrese la tecnica del empleado con la tecnologia: "))
        
        # --------- REGLAS ---------
        hay_recomendacion = False

        # Si es un modo de trabajo totalmente remoto se le reduce el maximo posible
        if disponibilidad_trabajo == "Part Time" and modalidad_trabajo == "Remoto":
            sueldo_maximo_a_pagar / 1.5

        if experiencia_laboral == 0 and cantidad_proyectos == 0 and cantidad_cursos == 0:
            print("🔹 Perfil sin experiencia: se recomienda comenzar como Trainee en", area_trabajo)

        # Si concuerdan en algunas de estasa opciones se considera que hay una recomendacion y se vuelve verdadera la flag
        if experiencia_laboral <= 2 and cantidad_proyectos >= 1 and cantidad_cursos >= 1:
            hay_recomendacion = True
            print("🔹 Perfil Junior con base práctica en", area_trabajo)

        if experiencia_laboral > 2 and cantidad_proyectos >= 2 and cantidad_cursos >= 2:
            hay_recomendacion = True
            print("🔹 Perfil Senior con experiencia sólida en", area_trabajo)

        if experiencia_laboral <= 2 and (cantidad_proyectos >= 2 or cantidad_cursos >= 3):
            hay_recomendacion = True
            print("🔹 Buen perfil para Junior avanzado en", area_trabajo)

        if experiencia_laboral > 2 and (nivel_ingles == 'B2' or nivel_ingles == 'C1' or nivel_ingles == 'C2' or modalidad_trabajo == "Remoto"):
            hay_recomendacion = True
            print("🔹 Perfil apto para trabajos internacionales en", area_trabajo)

        # Si la flag es verdadera el sueldo incremente
        if hay_recomendacion == True:
            sueldo_maximo_a_pagar *= 1.25

        if sueldo_pretendido > 600000 and (experiencia_laboral > 2 or cantidad_proyectos >= 3):
            print("🔹 Perfil orientado a puestos de alto nivel en", area_trabajo)

        if not experiencia_laboral == 0 and cantidad_proyectos == 0:
            print("🔹 Tiene experiencia pero debería reforzar con proyectos")

        if sueldo_pretendido >= 200000 and sueldo_pretendido <= 400000:
            print("🔹 Expectativa salarial acorde a puestos iniciales")

        if nivel_ingles == 'B1' or nivel_ingles == 'B2' or nivel_ingles == 'C1' or nivel_ingles == 'C2' and experiencia_laboral > 1 and cantidad_proyectos >= 1:
            print("🔹 Puede aplicar a trabajos con inglés en", area_trabajo)

        if modalidad_trabajo == "Remoto" and nivel_ingles == 'B1' or nivel_ingles == 'B2' or nivel_ingles == 'C1' or nivel_ingles == 'C2' and experiencia_laboral >= 1:
            print("🔹 Buen perfil para trabajo remoto en", area_trabajo)

        if cantidad_cursos >= 3 and cantidad_proyectos >= 2 and experiencia_laboral <= 2:
            print("🔹 Perfil autodidacta con potencial en", area_trabajo)

        if sueldo_pretendido > 700000 and experiencia_laboral <= 2 and cantidad_proyectos < 2:
            print("🔹 Expectativa salarial alta para el nivel actual")

        if not recomendacion_ingles == False and disponibilidad_trabajo == 'Part Time':
            print(mensaje_ingles)

        if compatibilidad_sueldo == False and (sueldo_pretendido - sueldo_maximo_a_pagar > 300000):
            print(f"❌ Hay una diferencia de sueldos considerable, no es posible cumplir con tus requisitos estimados!\n » Sueldo maximo posible: {sueldo_maximo_a_pagar}")
            pregunta_final = input("Aceptarias el puesto igualmente? \n [SI/NO]: ")

            if pregunta_final == 'SI':
                print('✅🗣️ Contratado')
            else:
                print('❌😞 Lamentamos no cumplir con tus espectativas!')
        
        # Al tener todos los datos se imprime los datos del usuario y termina el if
        print(f'\n{barra_arriba}                     📋DATOS📋'
        f'\n  » Nombre: x \n  » Apellido: x \n  » Edad: x\n  » DNI: x'
        f'\n  » Sueldo pretendido: x \n  » Sueldo maximo a pagar: x'
        f'\n  » Experiencia laboral: x \n  » Nivel de ingles: x'
        f'\n  » Disponibilidad laboral: x\n  » Modalidad laboral: x'
        f'\n  » area_trabajo laboral: x \n  » Nivel de tecnica: x{barra_abajo}') 

'''
🔹 SPRINT 2 – Procesamiento múltiple y estadísticas Bloque Conceptual – Estructuras repetitivas 
Objetivo técnico 
- Permitir múltiples consultas y generar análisis agregados. 

Requerimientos obligatorios 
- Validaciones ✅
    Cada dato debe: 
    • Validar tipo. 
    • Validar rango. 
    • Permitir reintento en caso de error. 
    • Evitar que el programa se rompa. 

No se aceptan entradas sin validación. 
Procesamiento múltiple  

- El sistema debe: 
    • Permitir ingreso de múltiples usuarios. 
    • Finalizar solo cuando el usuario lo indique. 
    • Mantener acumuladores y contadores. 

Estadísticas obligatorias 
Como mínimo el programa deberá calcular:
    • 1 promedio general.
    • 1 promedio condicionado.
    • 1 máximo general.
    • 1 máximo condicionado por varias variables.
    • 1 mínimo (puede ser condicionado o no).
    • 1 conteo de frecuencia de recomendaciones.
    • Porcentajes (no condicionados y condicionados)
    • 1 gráfico presentado por consola.
Las estadísticas deben:
    • Calcularse correctamente.
    • No estar hardcodeadas.
    • Utilizar contadores y acumuladores.
Estructura técnica esperada
Uso correcto de:
    • While o for según corresponda.
    • Contadores.
    • Acumuladores.
    • Variables de seguimiento.
    • Máximos y mínimos, afectados por condiciones.
    • Uso correcto de Banderas.
    • Porcentajes y promedios correctamente calculados
'''