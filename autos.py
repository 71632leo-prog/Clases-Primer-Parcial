class Autos:
    def __init__(self, id_auto, marca, modelo, year, color):
        self.id = id_auto
        self.marca = marca
        self.modelo = modelo
        self.year = year
        self.color = color

    def actualizarEstado(self):
        print(f"El estado del auto {self.marca} {self.modelo} (ID: {self.id}) ha sido actualizado.")

    def obtenerHistorialMantenimiento(self):
        print(f"Obteniendo el historial de mantenimiento para el auto ID: {self.id}...")

# Objeto 
if __name__ == "__main__":
    mi_auto = Autos(1, "Ford", "Mustang", 2024, "Rojo")
    print(f"Auto creado: {mi_auto.marca} {mi_auto.modelo}")
    mi_auto.actualizarEstado()
    mi_auto.obtenerHistorialMantenimiento()