n = 10

while n > 0:
    n -= 1
    articulo = input("Ingrese el nombre del articulo: ")
    precio_original = float(input("Ingrese el precio del articulo: "))
    clave = input("Ingrese la clave. Puede ser 01 ó 02: ")
    precio_con_descuento = 0

    if clave == "01":
        print("El precio del articulo", articulo.upper(), "es de:", precio_original)
        print("Usted seleccionó la clave 01, que equivale al 10% de descuento")
        precio_con_descuento = round(precio_original / 1.10)
        print("El precio con descuento del articulo", articulo.upper(), "es de:", precio_con_descuento)
    elif clave == "02":
        print("El precio del articulo", articulo.upper(), "es de:", precio_original)
        print("Usted seleccionó la clave 01, que equivale al 20% de descuento")
        precio_con_descuento = round(precio_original / 1.20)
        print("El precio con descuento del articulo", articulo.upper(), "es de:", precio_con_descuento)
    else: 
        print("**** El valor ingresado no es correcto, intente nuevamente! ****")
        n += 1
    
    print("****** Número de artículos restantes:", n, " ********")