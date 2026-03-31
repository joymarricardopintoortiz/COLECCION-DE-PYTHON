n = int(input("Ingrese numero de inversores: "))
contador = 0
capital_total_inversores = 0
total_interes_banco = 0


while n > 0:
    nombre_inversor = input("Ingrese el nombre del inversor: ")
    capital_invertir = float(input("Ingrese el capital que desea invertir: "))

    contador = contador + 1

    if capital_invertir > 0:

        simulacion = capital_invertir * 0.02

        print("Nombre del inversor", contador, "-", nombre_inversor)
        print("La persona quiere invertir:", capital_invertir)
        print("La simulacion del interés mensual es de:", simulacion)
        print("__________________")

        capital_total_inversores = capital_total_inversores + capital_invertir

        total_interes_banco = capital_total_inversores * 0.02

        n = n - 1
    else:
        print("El capital no puede ser negativo. Inténtelo de nuevo para este inversor.")

print("Capital total invertido por todos los inversores:", capital_total_inversores)
print("El valor total de intereses bancarios es:", total_interes_banco)
print("__________________")