n = int(input("Ingrese el número de obreros: "))
totalSalariosMensuales = 0

while n > 0:
    obrero = input("Ingrese el nombre del obrero: ")
    horas_trabajadas = int(input("Ingrese el número de horas trabajadas: "))
    salario_semanal = 0

    if horas_trabajadas <= 40:
        salario_semanal = 16000 * horas_trabajadas
        print(f"El salario semanal del obrero {obrero.upper()} es: ${salario_semanal}")
    elif horas_trabajadas > 40:
        salario_semanal = (16000 * 40) + ((horas_trabajadas - 40) * 20000)
        print(f"El salario semanal del obrero {obrero.upper()} es: ${salario_semanal}")

    salario_mensual = salario_semanal * 4
    print(f"El salario mensual del obrero {obrero.upper()} es: ${salario_mensual}")
    print("__________________")

    totalSalariosMensuales += salario_mensual

    n -= 1

print("************************")
print(f"El total de salarios mensuales es: ${totalSalariosMensuales}")