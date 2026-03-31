nombre = input("ingrese el nombre:")
cont = int(input("ingrese el numero de repeticiones: "))
nota1 = float(input("ingrese la nota 1: "))
nota2 = float(input("ingrese la nota 2: "))
nota3 = float(input("ingrese la nota 3: "))

notafinal = (nota1 + nota2 + nota3) / 3

print("ingresa su nombre: ", nombre)
print("ingresa su nota 1: ", nota1)
print("ingresa su nota 2: ", nota2)
print("ingresa su nota 3: ", nota3)

notafinal <- (nota1 + nota2 + nota3) / 3
print("la informacion del alumno es: ", nombre)
print("----------")
print("nombre: ", nombre)
print("notafinal: ", notafinal)

if notafinal >= 3:
    print("aprobado")
else:
    print("reprobado")

print("digite 1 = si desea repetir, 0 = no desea repetir: ", cont)