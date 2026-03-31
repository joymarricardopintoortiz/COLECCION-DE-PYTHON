n = int(input("ingrese el numero de camisas a comprar: "))
precio_unitario = 150000

if n >= 3:
    a_pagar = round(precio_unitario * n / 1.2)
    print("el precio a pagar es de: ", a_pagar, "aplicando el descuento del 20%")
else:
    a_pagar = round(precio_unitario * n / 1.10)
    print("el precio a pagar es de: ", a_pagar, "aplicando el descuento del 10%")