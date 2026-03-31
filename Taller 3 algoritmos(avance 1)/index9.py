cantidad_alumnos_aprobados = 0
total_alumnos_evaluados = 0
porcentaje_alumnos_reprobados = 0

while True:
    alumno = input("ingrese el nombre del alumno: ")
    nota_1 = float(input("ingrese la nota del alumno: "))
    nota_2 = float(input("ingrese la nota del alumno "))
    nota_3 = float(input("ingrese la nota del alumno: "))

    nota_alumno = (nota_1 + nota_2 + nota_3) / 3
    print("el promedio del alumno", alumno, " es de:", nota_alumno)

    total_alumnos_evaluados += 1

    if nota_alumno >= 3.5:
        cantidad_alumnos_aprobados += 1
    else:
        cantidad_alumnos_aprobados = (total_alumnos_evaluados - cantidad_alumnos_aprobados) / total_alumnos_evaluados * 100

        flag = int(input("ingrese 0 para salir, 1 para continuar con el siguiente alumno: "))
        print("________________________")

        if flag == 0:
            break

    print("cantidad de alumnos aprobados: ", cantidad_alumnos_aprobados)
    print("porcentaje de alumnos reprobados: ", porcentaje_alumnos_reprobados)
    print("total de alumnos evaluados: ", total_alumnos_evaluados)