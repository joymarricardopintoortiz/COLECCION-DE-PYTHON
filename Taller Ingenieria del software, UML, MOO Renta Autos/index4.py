class FACTURA:
    
    def __init__(self, numero_factura, subtotal, multa, metodo_pago):
        self.numero_factura = numero_factura
        self.subtotal = subtotal
        self.multa = multa
        self.metodo_pago = metodo_pago
        self.total = 0

    def calcular_total(self):
        self.total = self.subtotal + self.multa
        return self.total
    
    def aplicar_multa_por_retraso(self, valor):
        self.multa += valor
        print(f"Multa de {valor} aplicada.")

    def registrar_pago(self):
        print(f"Factura {self.numero_factura} pagada con {self.metodo_pago}. Total: {self.total}")

factura1 = FACTURA("FAC-001", subtotal=800000, multa=0, metodo_pago="PayPal")
factura1.aplicar_multa_por_retraso(50000)
factura1.calcular_total()
factura1.registrar_pago()