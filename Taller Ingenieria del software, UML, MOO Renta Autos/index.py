class CLIENTE:

    def __init__(self, nombre, direccion, telefono, tarjeta_credito, correo, contrasena):
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        self.tarjeta_credito = tarjeta_credito
        self.correo = correo
        self.contrasena = contrasena
    
    def registrarse(self):
        print(f"{self.nombre} ha sido registrado")

    def iniciar_sesion(self):
        print(f"{self.correo} ha iniciado sesión.")

    def reservar_auto(self):
        print(f"{self.nombre} está reservando un auto.")

    def cancelar_reserva(self):
        print(f"{self.nombre} ha cancelado su reserva.")

    def consultar_historial(self):
        print(f"Mostrando historial de rentas de {self.nombre}.")

cliente1 = CLIENTE("Joymar Ricardo", "Carrera 9 #13-15", "3107811997", "1234-5678-9012-3456", "joymargd2.2@gmail.com", "edamoda")
cliente1.registrarse()
cliente1.iniciar_sesion()
cliente1.reservar_auto()
cliente1.cancelar_reserva()
cliente1.consultar_historial()