cantidad = int(input("¿Cuántos elementos desea ingresar en la lista?: "))

lista = []

for i in range(cantidad):
    elemento = input(f"Ingrese el elemento {i+1}:")
    lista.append(elemento)

print("Lista original:")
print(lista)

lista_invertida = lista[::-1]
print("Lista invertida:")
print(lista_invertida)