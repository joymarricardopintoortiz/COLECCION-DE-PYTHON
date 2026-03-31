conexion = float(input("Ingrese la velocidad de su conexión (en Mbps): "))
archivo = float(input("Ingrese el tamaño del archivo (en MB): "))

if conexion > 20:
    velocidad_descarga = 10
elif conexion > 5:
    velocidad_descarga = 5
else:
    velocidad_descarga = 1

tiempo_segundos = archivo / (velocidad_descarga/8)

print("---RESULTADO---")
print(f"Velocidad de descarga asignada: {velocidad_descarga} Mbps")
print(f"Tiempo estimado de descarga: {tiempo_segundos:.2f} segundos")

if tiempo_segundos >= 60:
    minutos = tiempo_segundos/60
    print(f"Equivalente a: {minutos:.2f} minutos")