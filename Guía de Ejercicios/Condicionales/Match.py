#codigo increible

estacion = input("Ingrese la estación del año 🎋: ").lower()
viaje = "a definir"

match estacion:
    case "verano":
        viaje = "Mar del Plata y Cataratas"
    case "invierno":
        viaje = "Bariloche"
    case "primavera":
        viaje = "cualquier lugar menos Bariloche"
    case "otoño":
        viaje = "cualquier lugar que quiera 🍷"
    case _:
        viaje = "Error ❌, por favor escriba bien."

print(f"Recomendamos que usted viaje a {viaje}.")