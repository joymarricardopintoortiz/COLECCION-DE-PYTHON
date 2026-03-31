contraseña_guardada="contraseña"
entrada_usuario = input("Ingrese la contraseña: ")

if entrada_usuario.lower() == contraseña_guardada.lower():
    print("La contraseña es correcta.")
else:
    print("La contraseña es incorrecta.")