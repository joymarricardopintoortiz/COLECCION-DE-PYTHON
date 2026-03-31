import random

def obtener_opcion_usuario():
    opcion = input("Elige piedra, papel o tijera:").lower()
    while opcion not in ["piedra", "papel", "tijera"]:
        print("Opción incorrecta, intentalo de nuevo")
        opcion = input("Elige piedra, papel o tijera:").lower()
    return opcion

def obtener_opcion_computadora():
    opcion = random.choice(["piedra", "papel", "tijera"])
    return opcion

contador = 0

while True:
    contador += 1
    print(f"El contador es {contador}")

    opcion_usuario = obtener_opcion_usuario()
    opcion_computadora = obtener_opcion_computadora()

    print(f"Tú elegiste: {opcion_usuario}")
    print(f"El computador eligio: {opcion_computadora}")

    if opcion_usuario == opcion_computadora:
       print("¡Empate!")
       continue
    elif opcion_usuario == "piedra" and opcion_computadora == "tijera":
       print("¡Ganaste!")
       break
    elif opcion_usuario == "tijera" and opcion_computadora == "papel":
       print("¡Ganaste!")
       break
    elif opcion_usuario == "papel" and opcion_computadora == "piedra":
       print("¡Ganaste!")
       break
    else:
       print("¡Perdiste!")
       break