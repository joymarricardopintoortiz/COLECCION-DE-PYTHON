motor_encendido = True
temperatura = float(input("Ingrese la temperatura actual de la máquina (°C): "))

if temperatura > 80:
    motor_encendido = False
    print("Teperatura crítica. Motor apagado automáticamente.")
else:
    print("Temperatura normal. Motor sigue encendido")

print(f"Estado actual del motor: {"encendido" if motor_encendido else "apagado"}")