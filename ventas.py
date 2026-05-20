class Ventas:
    def __init__(self, numero, clave_cliente, id_auto, id_empleado, ciudad):
        self.numero = numero
        self.clave_cliente = clave_cliente
        self.id_auto = id_auto
        self.id_empleado = id_empleado
        self.ciudad = ciudad

    def procesarPago(self):
        print(f"Procesando el pago para la venta N° {self.numero} en la ciudad de {self.ciudad}...")

    def generarContrato(self):
        print(f"Contrato generado con éxito para el cliente {self.clave_cliente} por el auto {self.id_auto}.")

# Instancia
if __name__ == "__main__":
    nueva_venta = Ventas(1001, 101, 1, 5, "Leon")
    print(f"Iniciando transaccion N°: {nueva_venta.numero}")
    nueva_venta.procesarPago()
    nueva_venta.generarContrato()