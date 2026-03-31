articulos = int(input("ingrese el numero de articulos: "))
ganancia = 0

for i in range(1, articulos + 1):
    precio_compra = float(input("ingrese el precio de compra del articulo " + str(i) + ":"
""))
    precio_venta = precio_compra + 1.30
    ganancia = (precio_venta - precio_compra) + ganancia
    print("el precio de venta sugerido del articulo " + str(i)+ " es de:", precio_venta)

print("la ganancia obtenida es de:", ganancia)