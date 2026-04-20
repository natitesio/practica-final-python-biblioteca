class Libro:
    def __init__(self, titulo, autor, fecha_publicacion):
        self.titulo = titulo
        self.autor = autor
        self.fecha_publicacion = fecha_publicacion
        self.disponible = True
    
    def actualizar_informacion(self, titulo = None, autor=None, fecha_publicacion =None):
        if titulo:
            self.titulo = titulo
        if autor:
            self.autor = autor
        if fecha_publicacion:
            self.fecha_publicacion = fecha_publicacion
    
    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "Prestado"
        return f"Titulo del libro: {self.titulo}. Autor del libro: {self.autor}. Fecha de publicacion del libro: {self.fecha_publicacion}. Estado: {estado}"
    
        

