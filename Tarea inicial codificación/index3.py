N1 = float(input("Ingrese numero:"))
N2 = float(input("Ingrese numero:"))

SUMA = N1 + N2
RESTA = N1 - N2
MULTIPLICACION = N1 * N2

if N2 != 0:
    DIVISION = N1 / N2
else:
    DIVISION = "No se puede dividir por 0"

print ("La suma es:", SUMA)
print ("La resta es:", RESTA)
print ("La multiplicacion es:", MULTIPLICACION)
print ("La division es:", DIVISION)