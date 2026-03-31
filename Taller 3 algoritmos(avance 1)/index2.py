n = int(input("cantidad de vendedores: "))
sueldo_base = 2500000
comision = 0.1

while n > 0:
    nombre_vendedor = input("ingrese el nombre del vendedor: ")
    valor_ventas = float(input("ingrese el valor vendido por el agente: "))

    comision_vendedor = valor_ventas * comision
    total_a_pagar = sueldo_base + comision_vendedor

    print("nombre del vendedor:", nombre_vendedor)
    print("hizo un valor en ventas de:", valor_ventas)
    print("la comision del vendedor es de:", comision_vendedor)
    print("-------------")

    n = n - 1