from personaje import Personaje

class Arquero(Personaje):

    def __init__(self, nombre, nivel, vida, num_flechas):
        super().__init__(nombre, nivel, vida)
        self.num_flechas = num_flechas

    def atacar(self):

        if self.num_flechas > 0:
            self.num_flechas -= 1
            # self.num_flechas = self.num_flechas - 1
            print(f"{self.nombre} dispara una flecha")
        else:
            print(f"{self.nombre} no tiene flechas para atacar")

