edad = int(input("Ingrese su edad: "))
articulos = int(input("Ingrese la cantidad de artículos comprados:"))

if edad >= 18 and articulos >= 1:
    print("El usuario es mayor de edad y compró más de un artículo.")
else:
    print("No cumple con ambos condiciones.")