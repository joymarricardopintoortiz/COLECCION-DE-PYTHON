descuento = 0.2
descuentos_total = 0
cliente = 0

while True:
    cliente += 1
    valor_compra = float(input("ingrese el valor de a compra: "))

    if valor_compra >= 100000:
        descuento = valor_compra * descuento
        valor_con_descuento = valor_compra - descuento
        descuentos_total += descuento
        print("el descuento aplicado al cliente", cliente, "es de:", descuento, "y debe pagar", valor_con_descuento, "pesos")
    else:
        print("el cliente", cliente, "no tiene descuento y debe pagar", valor_compra, "pesos")

        print("_________________")
        flag = int(input("ingrese 0 para salir, 1 para continuar con el siguiente cliente: "))

        if flag == 0:
            break

print("el descuento total del almacen es de: ", descuentos_total, "pesos")