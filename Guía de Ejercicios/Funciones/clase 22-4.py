import random

def jugar_piedra_papel_tijera() -> str:
    aciertos_jugador = 0
    aciertos_maquina = 0
    ronda_actual = 0        

    def mostrar_elemento(eleccion_jugador : int, eleccion_maquina : int) -> str:
        if eleccion_jugador == 1:
            eleccion_jugador = str("Piedra")
        elif eleccion_jugador == 2:
            eleccion_jugador = str("Papel")
        else:
            eleccion_jugador = str("Tijera")
            
        if eleccion_maquina == 1:
            eleccion_maquina = str("Piedra")
        elif eleccion_maquina == 2:
            eleccion_maquina = str("Papel")
        else:
            eleccion_maquina = str("Tijera")
        
        return eleccion_jugador, eleccion_maquina
    
    def verificar_ganador_ronda(eleccion_jugador : int, eleccion_maquina : int) -> str:
        if eleccion_jugador == eleccion_maquina:
            return "Empate"
        else:
            if eleccion_jugador == 1 and eleccion_maquina == 3:
                return "Jugador"
            elif eleccion_jugador == 2 and eleccion_maquina == 1:
                return "Jugador"
            elif eleccion_jugador == 3 and eleccion_maquina == 2:
                return "Jugador"
            else:
                return "Máquina"
            
    def verificar_estado_partida(aciertos_jugador : int, aciertos_maquina : int, ronda_actual : int) -> bool:
        if ronda_actual == 3:
            return False
        if aciertos_jugador == 2:
            return False
        if aciertos_maquina == 2:
            return False
        else:
            return True
    
    def verificar_ganador_partida(aciertos_jugador : int, aciertos_maquina : int) -> str:
        if aciertos_jugador > aciertos_maquina:
            return "Jugador"
        elif aciertos_jugador < aciertos_maquina:
            return "Máquina"
        else:
            return "Empate"
    
    print("--------------------------------Es hora de jugar piedra, papel o tijera! ⚔️--------------------------------")
    while ronda_actual < 4:
        ronda_actual += 1
        print(f"Ronda {ronda_actual}")
        eleccion_maquina = int(random.randint(1, 3))
        eleccion_jugador = int(input("Por favor, haga su selección (1 = Piedra, 2 = Papel, 3 = Tijera): "))
        while eleccion_jugador != 1 and eleccion_jugador != 2 and eleccion_jugador != 3:
            eleccion_jugador = int(input("ERROR: Elección no válida, tiene que ser entre 1 y 3: "))

        print(f"--------------------------------Resultados de la ronda {ronda_actual}--------------------------------")
        print(f"El jugador eligió {mostrar_elemento(eleccion_jugador, eleccion_maquina)[0]} y la máquina eligió {mostrar_elemento(eleccion_jugador, eleccion_maquina)[1]}")
        print(f"El ganador de la ronda es: {verificar_ganador_ronda(eleccion_jugador, eleccion_maquina)}")
        if verificar_ganador_ronda(eleccion_jugador, eleccion_maquina) == "Jugador":
            aciertos_jugador += 1
        elif verificar_ganador_ronda(eleccion_jugador, eleccion_maquina) == "Máquina":
            aciertos_maquina += 1
        if verificar_estado_partida(aciertos_jugador, aciertos_maquina, ronda_actual) == False:
            print(f"El marcador final es: Jugador {aciertos_jugador} - Máquina {aciertos_maquina}")
            break
        else:
            print(f"El marcador actual es: Jugador {aciertos_jugador} - Máquina {aciertos_maquina}")
            print("--------------------------------Siguiente ronda--------------------------------")

    print(f"--------------------------------Resultados finales--------------------------------")
    print(f"El ganador de la partida es {verificar_ganador_partida(aciertos_jugador, aciertos_maquina)}")
        
jugar_piedra_papel_tijera()