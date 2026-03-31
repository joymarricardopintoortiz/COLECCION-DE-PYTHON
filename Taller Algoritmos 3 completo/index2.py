n = int(input("Ingrese el número de estudiantes: "))
suma_promedio_grupal = 0
definitiva_mayor = 0
definitiva_menor = 0

for i in range(1, n + 1):
    print("ESTUDIANTE", i)

    ponderado_parciales = 0
    ponderado_examen_final = 0
    ponderado_trabajo_final = 0

    parcial1 = float(input("Ingrese la calificación del primer parcial: "))
    parcial2 = float(input("Ingrese la calificación del segundo parcial: "))
    parcial3 = float(input("Ingrese la calificación del tercer parcial: "))

    if 0 <= parcial1 <= 5.0 and 0 <= parcial2 <= 5.0 and 0 <= parcial3 <= 5.0:
        ponderado_parciales = ((parcial1 + parcial2 + parcial3) / 3) * .55
    else: 
        print("La calificación de los parciales debe estar entre 0 y 5")

    examen_final = float(input("Ingrese la calificación del examen final: "))

    if 0 <= examen_final <= 5.0:
        ponderado_examen_final = examen_final * .30
    else: 
        print("La calificación del examen final debe estar entre 0 y 5")

    trabajo_final = float(input("Ingrese la calificación del trabajo final: "))

    if 0 <= trabajo_final <= 5.0:
        ponderado_trabajo_final = trabajo_final * .15
    else: 
        print("La calificación del trabajo final debe estar entre 0 y 5")

    promedio_final = ponderado_parciales + ponderado_examen_final + ponderado_trabajo_final