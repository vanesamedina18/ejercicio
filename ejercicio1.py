opcion = "si"

while opcion == "si":

    estudiante = input("Nombre del estudiante: ")

    total = 0

    
    for x in range(1, 6):
        calificacion = float(input(f"Ingrese la nota {x}: "))
        total += calificacion

    promedio = total / 5

    print("Nombre:", estudiante)
    print("Promedio final:", promedio)

    if promedio >= 4.5:
        print("Desempeño: Excelente")
    elif promedio >= 3:
        print("Desempeño: Aprobado")
    else:
        print("Desempeño: Reprobado")

    opcion = input("¿Desea registrar otro estudiante? (si/no): ")

print("Fin del programa")