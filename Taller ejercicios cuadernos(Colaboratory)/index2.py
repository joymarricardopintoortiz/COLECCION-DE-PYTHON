f1 = input("Ingrese la primera frase: ")
f2 = input("Ingrese la segunda frase: ")

repetidas = []

for letra1, letra2 in zip(f1, f2):
    if letra1 == letra2 and letra1.isalpha():
        repetidas.append(letra1)

print("Letras repetidas en la misma posición: ", repetidas)