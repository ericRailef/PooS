

class Personaje:
    
    def __init__(self, nombre, nivel, vida):
        self.nombre = nombre
        self.nivel = nivel
        self.vida = vida
    
    def atacar(self):
        print(f"{self.nombre} realiza un ataque")
        
