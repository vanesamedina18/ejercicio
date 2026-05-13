opcion = "si"

while opcion == "si":

    estudi = input("Nombre del estudiante: ")

    total = 0

    for x in range(1, 6):
        calificacion = float(input("Ingrese la nota: "))
        total += calificacion

    prom = total / 5

    print("Nombre:", estudi)
    print("Promedio final:", prom)

    if prom >= 4.5:
        print("Desempeño: Excelente")
    elif prom >= 3:
        print("Desempeño: Aprobado")
    else:
        print("Desempeño: Reprobado")

    opcion = input("¿Desea registrar otro estudiante? (si/no): ")

print("Fin del programa")