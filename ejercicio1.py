print("   SISTEMA DE REGISTRO DE NOTAS")

opcion = "si"

while opcion == "si":

    print(" Registro de estudiante")

    estudiante = input("Ingrese el nombre del estudiante: ")

    total = 0

   
    for x in range(1, 6):

        while True:
            calificacion = float(input(f"Ingrese la nota #{x} (0.0 a 5.0): "))

           
            if 0 <= calificacion <= 5:
                break
            else:
                print("Error: la nota debe estar entre 0 y 5.")

        total += calificacion

    
    promedio = total / 5

    print("RESULTADOS")
    print(f"Estudiante : {estudiante}")
    print(f"Promedio   : {round(promedio, 2)}")

   
    if promedio >= 4.5:
        print("Desempeño  : Excelente ")
    elif promedio >= 3:
        print("Desempeño  : Aprobado ")
    else:
        print("Desempeño  : Reprobado ")

   

    opcion = input("\n¿Desea registrar otro estudiante? (si/no): ").lower()

print("Programa finalizado correctamente.")