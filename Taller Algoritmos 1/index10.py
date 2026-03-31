numero = int(input("Ingrese un número entero del 1 al 10: "))

if numero >= 1 and numero <= 10:
    print(f"Tabla de multiplicar del {numero}:")
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")
else:
    print("El número ingresado no está entre 1 y 10.")