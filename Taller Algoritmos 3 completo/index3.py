n = int(input("ingrese el numero de estudiantes: "))

cantidad_hombres = 0
cantidad_mujeres = 0
total_estudiantes = 0

while True:
    genero = (input("ingrese el genero de el/la estudiante: ")).lower()
    n -= 1

    if genero =="f":
        cantidad_mujeres += 1
        total_estudiantes += 1
    elif genero == "m":
        cantidad_hombres += 1
        total_estudiantes += 1
    else:
        print("**** el valor ingresado no es correcto, intente nuevamente! ****")
        n += 1

    if n == 0:
        break

porcentaje_mujeres = round((cantidad_mujeres / total_estudiantes) * 100, 1)
porcentaje_hombres = round((cantidad_hombres / total_estudiantes) * 100, 1)

print("***************total de estudiantes: ", total_estudiantes)
print(f"el porcentaje de mujeres en el salon es de {porcentaje_mujeres}% ")
print(f"el porcentaje de hombres en el salon es de {porcentaje_mujeres}% ")