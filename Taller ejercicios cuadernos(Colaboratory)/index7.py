estrato = int(input("Ingrese su estrato (1 o 2): "))
edad = int(input("Ingrese el valor de la matrícula en pesos: "))
valor_matricula = float(input("Ingrese el valor de la matrícula en pesos: "))

if estrato == 1:
    if edad < 18:
        descuento = 0.20
    else:
        descuento = 0.15