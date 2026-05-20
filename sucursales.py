class Sucursales:
    def __init__(self, clave, nombre, ubicacion, actividad, ciudad):
        self.clave = clave
        self.nombre = nombre
        self.ubicacion = ubicacion
        self.actividad = actividad
        self.ciudad = ciudad

    def consultarStock(self):
        print(f"Consultando el inventario disponible en la sucursal: {self.nombre} ({self.ciudad})...")

    def calcularIngresos(self):
        print(f"Calculando los ingresos totales generados en la sucursal {self.nombre}...")

# Instancia
if __name__ == "__main__":
    sucursal_bajio = Sucursales(202, "Sucursal Centro", "Av. Principal 123", "Venta y Renta", "Leon")
    print(f"Sucursal abierta: {sucursal_bajio.nombre}")
    sucursal_bajio.consultarStock()
    sucursal_bajio.calcularIngresos()