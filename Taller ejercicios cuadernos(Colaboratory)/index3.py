# Ejercicio 3 - Colecciones en Python

lista = []

def ingresar_lista():
    global lista
    lista = []
    print("Ingrese números a la lista (número negativo para terminar):")
    while True:
        num = int(input("Número: "))
        if num < 0:
            break
        lista.append(num)
    print("Lista guardada:", lista)

def ordenar_lista():
    if lista:
        print("Lista ordenada:", sorted(lista))
    else:
        print("¡Primero debe ingresar una lista!")

def promedio_lista():
    if lista:
        promedio = sum(lista) / len(lista)
        print(f"El promedio de la lista es: {promedio:.2f}")
    else:
        print("¡Primero debe ingresar una lista!")

def buscar_elemento():
    if not lista:
        print("¡Primero debe ingresar una lista!")
        return
    valor = int(input("Ingrese el número a buscar: "))
    if valor in lista:
        veces = lista.count(valor)
        print(f"El número {valor} aparece {veces} vez/veces en la lista.")
    else:
        print(f"El número {valor} no está en la lista.")

while True:
    print("Aplicaciones con Listas")
    print("1. Ingresar lista nueva")
    print("2. Ordenar lista")
    print("3. Promedio lista")
    print("4. Buscar elemento")
    print("5. Salir")

    opcion = input("Seleccione una opción (1-5):").strip()

    if opcion == "1":
        ingresar_lista()
    elif opcion == "2":
        ordenar_lista()
    elif opcion == "3":
        promedio_lista()
    elif opcion == "4":
        buscar_elemento()
    elif opcion == "5":
        print("¡Programa finalizado!")
        break
    else:
        print("Opción inválida. Intente de nuevo.")