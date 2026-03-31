n = int(input("ingrese el numero de clientes: "))
contador = 0
descuento = .15

while True:
    contador += 1

    valor_compra = float(input(f"ingrese el valor de la compra del cliente numero {contador}: "))

    valor_final = valor_compra / (1 + descuento)
    print(f"el descuento aplicado al cliente {contador} es de: {int(descuento * 100)}% y debe pagar {round(valor_final, 2)} pesos")

    if contador == n:
        break