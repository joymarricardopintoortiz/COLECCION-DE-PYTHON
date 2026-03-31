inversionistas = 3
inversionista_1 = 0
inversionista_2 = 0
inversionista_3 = 0
capital_total = 0

for i in range(1, inversionistas + 1):
    capital_invertir = float(input("Ingrese el capital que desea invertir el inversionista " + str(i) + ": "))
    capital_total = capital_total + capital_invertir

    if i == 1:
        inversionista_1 = capital_invertir
    elif i == 2:
        inversionista_2 = capital_invertir
    elif i == 3:
        inversionista_3 = capital_invertir

porcentaje_1 = round((inversionista_1 / capital_total) * 100, 2)
porcentaje_2 = round((inversionista_2 / capital_total) * 100, 2)    
porcentaje_3 = round((inversionista_3 / capital_total) * 100, 2)

print("El capital total invertido es de:", capital_total)
print("El porcentaje de capital invertido por cada inversionista es:")
print("Inversionista 1:", str(porcentaje_1) + "%")
print("Inversionista 2:", str(porcentaje_2) + "%")
print("Inversionista 3:", str(porcentaje_3) + "%")