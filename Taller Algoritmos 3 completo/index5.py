cantidadEnPesos = float(input("ingrese la cantidad en pesos que quiere cambiar: "))
cantidadEnDolares = float(input("ingrese el valor del dolar hoy: "))

pesosADolares = cantidadEnPesos / cantidadEnDolares

print(f"la cantidad COP {cantidadEnPesos} ** en dolares es equivalente a USD {round(pesosADolares, 2)}")