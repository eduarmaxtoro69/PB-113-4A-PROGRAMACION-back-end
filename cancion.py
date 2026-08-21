from contenido import Contenido

class Cancion(Contenido):
    def __init__(self, titulo, duracion, genero):
        super().__init__(titulo, duracion)
        self.genero = genero


    def reproducir(self):
        print(f"reproduciendo cancion:. . .{self.titulo}")


    def mostrar_informacion(self):
        print("\n ---CANCION---")
        print(f"titulo: {self.titulo}")
        print(f"duracion: {self.duracion}")
        print(f"genero: {self.genero}")
        