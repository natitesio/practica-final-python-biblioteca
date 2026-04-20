class Usuarios:
    def __init__(self, nombre, direccion, telefono):
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        self.historial_prestamos = []
    
    def actualizar_informacion(self, direccion=None, telefono=None):
        if direccion:
            self.direccion = direccion
        if telefono:
            self.telefono = telefono
    
    def mostrar_informacion(self):
        return f"Cliente: {self.nombre}. Direccion: {self.direccion}. Telefono: {self.telefono}"
    
    def registrar_prestamo(self, prestamos):
        self.historial_prestamos.append(prestamos)
    