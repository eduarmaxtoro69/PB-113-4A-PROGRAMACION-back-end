from contenido import Contenido

class Podcast(Contenido):
    def __init__(self, titulo, duracion, categoria, cant_episodios):
        super().__init__(titulo, duracion)
        self.categoria = categoria
        self.cant_episodios = cant_episodios




    #POLIMORFISMO
    def reproducir(self):
        print ( f"reproduciendo podcast:. . .{self.titulo}"
               f"Episodio: (self.cant_episodios)" )


    def mostrar_informacion(self):
        print("\n ---PODCAST---")
        print(f"titulo: {self.titulo}")
        print(f"duracion: {self.duracion}")
        print(f"categoria: {self.categoria}")
        print(f"cantidad de episodios: {self.cant_episodios}")