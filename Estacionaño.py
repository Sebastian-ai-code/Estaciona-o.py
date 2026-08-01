# estacionesDelAnio.py

print("=== MENÚ ===")
print("1. Determinar la estación del año")
print("2. Salir")

opcion = input("Seleccione una opción (1 o 2): ")

match opcion:
    case "1":
        mes = int(input("Número de mes (1-12): "))

        if mes < 1 or mes > 12:
            print("Estación: mes inválido")
        else:
            match mes:
                case 12 | 1 | 2:
                    print("Estación: invierno")
                case 3 | 4 | 5:
                    print("Estación: primavera")
                case 6 | 7 | 8:
                    print("Estación: verano")
                case 9 | 10 | 11:
                    print("Estación: otoño")

    case "2":
        print("Gracias por usar el programa.")

    case _:
        print("Opción inválida.")
