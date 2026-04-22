class CONTRATO:

    def __init__(self, numero_contrato, kilometraje_entrega, hora_inicio, seguros, conductores):
        self.numero_contrato = numero_contrato
        self.kilometraje_entrega = kilometraje_entrega
        self.hora_inicio = hora_inicio
        self.seguros = seguros
        self.conductores = conductores

    def imprimir_contrato(self):
        print(f"Contrato {self.numero_contrato} generado.")
        print(f"Kilometraje entrega: {self.kilometraje_entrega}")
        print(f"Hora inicio: {self.hora_inicio}")
        print(f"Seguros incluidos: {self.seguros}")
        print(f"Conductores adicionales: {', '.join(self.conductores)}")

    def registrar_firma_cliente(self):
        print(f"Contrato {self.numero_contrato} firmado por el cliente.")

    def anexar_seguro(self, nuevo_seguro):
        self.seguros.append(nuevo_seguro)
        print(f"Seguro '{nuevo_seguro}' agregado al contrato.")

contrato1 = CONTRATO("CON-101", kilometraje_entrega=15000, hora_inicio="2025-08-05 09:00", seguros=["Responsabilidad civil"], conductores=["Joymar Ricardo", "Sergio Ramirez"])
contrato1.imprimir_contrato()
contrato1.anexar_seguro("Robo total")
contrato1.registrar_firma_cliente()