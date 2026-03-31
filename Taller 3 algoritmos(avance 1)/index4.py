n = int(input("Ingrese el número de obreros: "))

SALARIO_MINIMO = 1500000
contador_obreros_con_dos_salarios_minimos = 0

for i in range(n):
    obrero = input("Ingrese el nombre del obrero: ")
    salario = float(input("Ingrese el salario del obrero: "))
    incremento = salario * 0.25
    salario_nuevo = salario + incremento

    if salario_nuevo >= (SALARIO_MINIMO * 2):
        contador_obreros_con_dos_salarios_minimos += 1

    print("El obrero", obrero, "tiene un nuevo salario de:", salario_nuevo)
    print("__________________")

print("El número de obreros con un salario igual o mayor de dos salarios mínimos es:", contador_obreros_con_dos_salarios_minimos)