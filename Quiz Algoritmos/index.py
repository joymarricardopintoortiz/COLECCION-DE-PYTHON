nombre = input("ingrese el nombre: ")
nota1 = float(input("ingrese la nota 1: "))
nota2 = float(input("ingrese la nota 2: "))
nota3 = float(input("ingrese la nota 3: "))

notafinal = (nota1 + nota2 + nota3) / 3

print("La informacion del alumno es: ", nombre)
print("------------")
print("nombre: ", nombre)
print("notafinal: ", notafinal)

if notafinal >= 3:
    print("aprobado")
else:
    print("reprobado")