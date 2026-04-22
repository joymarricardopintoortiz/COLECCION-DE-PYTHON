class VEHICULO:

    def __init__(self, placa, marca, modelo, tipo, kilometraje, estado):
        self.placa = placa
        self.marca = marca
        self.modelo = modelo
        self.tipo = tipo
        self.kilometraje = kilometraje
        self.estado = estado

    def consultar_disponibilidad(self):
        if self.estado.lower() == "disponible":
            print(f"El vehículo {self.placa} está disponible.")
            return True
        else:
            print(f"El vehículo {self.placa} no está disponible (estado: {self.estado}).")
            return False

    def actualizar_estado(self, nuevo_estado):
        self.estado = nuevo_estado
        print(f"El estado del vehículo {self.placa} ha sido actualizado a {nuevo_estado}.")

    def registrar_kilometraje(self, nuevo_kilometraje):
        self.kilometraje = nuevo_kilometraje
        print(f"Kilometraje del vehículo {self.placa} actualizado a {nuevo_kilometraje} km.")

    def asignar_reserva(self, numero_reserva):
        if self.estado.lower() == "disponible":
            self.estado = "Reservado"
            print(f"Vehículo {self.placa} asignado a la reserva {numero_reserva}.")
        else:
            print(f"No se puede asignar el vehículo {self.placa} porque no está disponible.")

vehiculo1 = VEHICULO(placa="DEF456", marca="Chevrolet", modelo="Onix", tipo="Lujo", kilometraje=18000, estado="Disponible")
vehiculo1.consultar_disponibilidad()
vehiculo1.asignar_reserva("RES-003")
vehiculo1.actualizar_estado("Rentado")
vehiculo1.registrar_kilometraje(18500)