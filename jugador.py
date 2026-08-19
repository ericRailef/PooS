
class Jugador:

    def __init__(self, nombre, personaje):
        self.nombre = nombre
        self.personaje = personaje

    def mostrar_personaje(self):
        print(f"Jugador: {self.nombre}")
        print(f"Personaje {self.personaje.nombre}")

    
        