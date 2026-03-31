import random

lista_palabras = ["hola", "adios", "buenos", "dias", "buenas"]
errores_maximos = 6

while True:
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Agregar palabra")
    print("2. Configurar errores permitidos")
    print("3. Jugar")
    print("4. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        palabra = input("Escribe una palabra a agregar: ").lower()
        if palabra.isalpha():
            lista_palabras.append(palabra)
            print(f"La palabra '{palabra}' ha sido agregada.")
        else:
            print("Solo se permiten letras.")

    elif opcion == "2":
        try:
            nuevo_valor = int(input("¿Cuántos errores máximos quieres permitir?: "))
            if nuevo_valor > 0:
                errores_maximos = nuevo_valor
                print(f"Errores máximos actualizados a {errores_maximos}.")
            else:
                print("Debe ser un número mayor que 0.")
        except ValueError:
            print("Entrada inválida. Debes ingresar un número.")

    elif opcion == "3":
        if not lista_palabras:
            print("No hay palabras disponibles para jugar. Agrega una primero.")
            continue

        palabra_secreta = random.choice(lista_palabras)
        palabra_oculta = ["_" for _ in palabra_secreta]
        letras_adivinadas = []
        errores = 0

        print("\n--- ¡A jugar al Ahorcado! ---")

        while True:
            print("\nPalabra:", " ".join(palabra_oculta))
            print(f"Errores: {errores} / {errores_maximos}")
            letra = input("Adivina una letra: ").lower()

            if not letra.isalpha() or len(letra) != 1:
                print("Por favor, ingresa solo una letra.")
                continue

            if letra in letras_adivinadas:
                print("Ya adivinaste esa letra.")
                continue

            letras_adivinadas.append(letra)

            if letra in palabra_secreta:
                print("¡Bien! La letra está en la palabra.")
                for i in range(len(palabra_secreta)):
                    if palabra_secreta[i] == letra:
                        palabra_oculta[i] = letra
            else:
                print("Incorrecto.")
                errores += 1

            if "_" not in palabra_oculta:
                print("\n¡Felicidades! Adivinaste la palabra:", palabra_secreta)
                break

            if errores >= errores_maximos:
                print("\nHas perdido. La palabra era:", palabra_secreta)
                break

    elif opcion == "4":
        print("Gracias por jugar. ¡Hasta luego!")
        break

    else:
        print("Opción inválida. Intenta de nuevo.")