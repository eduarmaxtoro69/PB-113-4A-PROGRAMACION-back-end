class contenido:

    #Metodo constructor
    def __init__(self, titulo, duracion):

        #Estructura de clase// valor de la clase
        self.titulo = titulo
        self.duracion = duracion


    #Metodos de la clase
    def reproducir(self):

        print(f"Reproduciendo...")

    def mostrar_informacion(self):

        print(f"Titulo: {self.titulo}")
        print(f"Duracion: {self.duracion}")