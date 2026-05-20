class Empleados:
    def __init__(self, id_empleado, clave_sucursal, nombre, apellido, edad):
        self.id = id_empleado
        self.clave_sucursal = clave_sucursal
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad

    def asignarSucursal(self):
        print(f"Empleado {self.nombre} asignado con éxito a la sucursal {self.clave_sucursal}.")

    def calcularComisiones(self):
        print(f"Calculando las comisiones del mes para {self.nombre} {self.apellido}...")

# Instancia
if __name__ == "__main__":
    empleado1 = Empleados(5, 202, "Carlos", "Perez", 30)
    print(f"Empleado activo: {empleado1.nombre}")
    empleado1.asignarSucursal()
    empleado1.calcularComisiones()