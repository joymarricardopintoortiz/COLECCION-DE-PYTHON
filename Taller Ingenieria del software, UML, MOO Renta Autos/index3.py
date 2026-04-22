class EMPLEADO:

    def __init__(self, nombre, id_empleado, cargo):
        self.nombre = nombre
        self.id_empleado = id_empleado
        self.cargo = cargo

    def registrar_auto(self, placa, modelo):
        print(f"{self.nombre} ha registrado el vehículo {modelo} con placa {placa}.")

    def validar_datos_cliente(self, cliente_nombre):
        print(f"{self.nombre} está validando los datos del cliente {cliente_nombre}.")

    def generar_contrato(self, numero_contrato):
        print(f"{self.nombre} ha generado el contrato número {numero_contrato}.")

    def registrar_devolucion(self, placa):
        print(f"{self.nombre} ha registrado la devolución del vehículo con placa {placa}.")

    def realizar_reserva_rapida(self, cliente_nombre, tipo_vehiculo):
        print(f"{self.nombre} ha realizado una reserva rápida para {cliente_nombre} con un vehículo tipo {tipo_vehiculo}.")

empleado1 = EMPLEADO(nombre="Sergio Ramirez", id_empleado="EMP-102", cargo="Asesor de reservas")
empleado1.registrar_auto("ABC123", "")
empleado1.validar_datos_cliente("Joymar Ricardo")
empleado1.generar_contrato("CON-202")
empleado1.registrar_devolucion("XYZ789")
empleado1.realizar_reserva_rapida("Joymar Ricardo", "Lujo")