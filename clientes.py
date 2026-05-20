class Clientes:
    def __init__(self, clave, nombre, apellido, sexo, edad):
        self.clave = clave
        self.nombre = nombre
        self.apellido = apellido
        self.sexo = sexo
        self.edad = edad

    def consultarHistorial(self):
        print(f"Consultando el historial de compras del cliente {self.nombre} {self.apellido}...")

    def actualizarPerfilSocio(self):
        print(f"El perfil del socio {self.nombre} (Clave: {self.clave}) se actualizó correctamente.")

# Instancia 
if __name__ == "__main__":
    cliente1 = Clientes(101, "Alexa", "Hernandez", "Femenino", 21)
    print(f"Cliente registrado: {cliente1.nombre} {cliente1.apellido}")
    cliente1.consultarHistorial()
    cliente1.actualizarPerfilSocio()