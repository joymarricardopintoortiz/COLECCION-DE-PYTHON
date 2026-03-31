nombre = input("ingrese el nombre: ")
numest = int(input("ingrese el numero de estudiantes: "))
nota1 = float(input("ingrese la nota 1: "))
nota2 = float(input("ingrese la nota 2: "))
nota3 = float(input("ingrese la nota 3: "))

notafinal = (nota1 + nota2 + nota3) / 3

print("cuantos estudiantes va a registrar: ", numest)

if numest >= 0:
    print("ingresa su nombre: ", nombre)
    print("ingresa su nota 1: ", nota2)
    print("ingresa su nota 2: ", nota2)
    print("ingresa su nota 3: ", nota3)

notafinal <- (nota1 + nota2 + nota3) / 3
print("la informacion del alumno es: ", nombre)
print("--------")
print("nombre: ", nombre)
print("notafinal: ", notafinal)

if notafinal >= 3:
    print("aprobado")
else:
    print("reprobado")
    numest = numest - 1