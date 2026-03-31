presion = float(input("ingrese la presion del aire: "))
volumen = float(input("ingrese el volumen del aire: "))
temperatura = float(input("ingrese la temperatura del aire: "))

masa = (presion * volumen) / (0.37 * (temperatura + 460))

print(f"***********\n la masa es de {masa}")