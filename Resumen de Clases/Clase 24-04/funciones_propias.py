#region .validar a int
def validar_str_a_int(cadena: str) -> bool:
    if type(cadena) == str:
        validado = True
        for caracter in cadena:
            validado_actual = False
            for caracter_valido in "0123456789":
                if caracter == caracter_valido:
                    validado_actual = True
                    break
            if not validado_actual:
                validado = False
                break
    else:
        validado = False
    return validado

#cadena_a_transformar_int = "127"
# print(validar_str_a_int(cadena_a_transformar_int))
#endregion

#region .validar a float
def validar_str_a_float(cadena: str) -> bool:
    if type(cadena) == str:
        validado = True
        contador_puntos = 0
        for caracter in cadena:
            validado_actual = False

            if caracter == ".":
                contador_puntos += 1
                if contador_puntos > 1:
                    validado = False
                    break
                else:
                    validado_actual = True
                continue
                
            for caracter_valido in "0123456789":
                if caracter == caracter_valido:
                    validado_actual = True
                    break
            if not validado_actual:
                validado = False
                break
    else:
        validado = False
    return validado

# float_a_transformar = "127.453"
# print(validar_str_a_float(float_a_transformar))
#endregion

#region .lower casero
cadena_con_mayusculas = "Hola Mundo"
def transformar_lower(cadena: str) -> str:
    cadena_final = ""
    for caracter in cadena:
        indice_caracter = ord(caracter)
        if indice_caracter >= 65 and indice_caracter <= 90:
            indice_caracter += 32
        nuevo_caracter = chr(indice_caracter)
        cadena_final += nuevo_caracter
    return cadena_final
# print(transformar_lower(cadena_con_mayusculas))
#endregion

#region .upper casero
cadena_con_mayusculas = "Hola Mundo"
def transformar_upper(cadena: str) -> str:
    cadena_final = ""
    for caracter in cadena:
        indice_caracter = ord(caracter)
        if indice_caracter >= 97 and indice_caracter <= 122:
            indice_caracter -= 32
        nuevo_caracter = chr(indice_caracter)
        cadena_final += nuevo_caracter
    return cadena_final

# print(transformar_upper(cadena_con_mayusculas))
#endregion

# region Gráfico de tres columnas
# print("▓")
def grafico_tres_columnas(valor_a : int, valor_b : int, valor_c : int, caracter_a : str = "▓", caracter_b : str = "▒", caracter_c : str = "░"):
    valor_maximo = valor_a
    if valor_b > valor_maximo:
        valor_maximo = valor_b
    if valor_c > valor_maximo:
        valor_maximo = valor_c

    for i in range(valor_maximo, 0, -1): #recorrer desde el valor C al 0, dando saltos de menos uno
        linea_actual = ""
        if valor_a >= i:
            linea_actual += caracter_a
        else:
            linea_actual += " "
        if valor_b >= i:
            linea_actual += caracter_b
        else:
            linea_actual += " "
        if valor_c >= i:
            linea_actual += caracter_c
        else:
            linea_actual += " "
        print(linea_actual)

grafico_tres_columnas(4, 6, 1)
#endregion  