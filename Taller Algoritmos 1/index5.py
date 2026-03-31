peso_peluches = 112
peso_electronica = 75

num_peluches = int(input("Ingrese el número de peluches vendidos: "))
num_electronica = int(input("Ingrese el número de electronica vendidos: "))

peso_total = (num_peluches * peso_peluches) + (num_electronica * peso_electronica)

print("El peso total del paquete es", peso_total, "gramos.")