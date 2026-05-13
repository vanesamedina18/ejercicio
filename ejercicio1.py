opcion = "si"

while opcion == "si":

    estudiante = input("Nombre del estudiante: ")

    total = 0

 
    for x in range(1, 6):

       
        while True:
            calificacion = float(input(f"Ingrese la nota {x} (0 a 5): "))

            if 0 <= calificacion <= 5:
                break
            else:
                print("Error: la nota debe estar entre 0 y 5.")

        total += calificacion

    promedio = total / 5

    print("Nombre:", estudiante)
    print("Promedio final:", round(promedio, 2))


    if promedio >= 4.5:
        print("Desempeño: Excelente")
    elif promedio >= 3:
        print("Desempeño: Aprobado")
    else:
        print("Desempeño: Reprobado")

    opcion = input("¿Desea registrar otro estudiante? (si/no): ").lower()

print("Fin del programa")