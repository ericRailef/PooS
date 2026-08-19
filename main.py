from personaje import Personaje
from mago import Mago
from guerrero import Guerrero
from arquero import Arquero
from jugador import Jugador

# Funcion principal
def main():

    # instancia de personaje
    nuevo_personaje = Personaje("Aragorn", 12, 100)

    nuevo_personaje.atacar()

    #instanciar objeto mago

    new_mage = Mago("Saruman", 15, 50, 150)

    new_mage.atacar()

    #instanciar Guerrero

    nuevo_guerrero = Guerrero("Conan", 8, 200, 22)

    nuevo_guerrero.atacar()

    #instaciar jugador

    player_uno = Jugador("Eric", nuevo_personaje)

    player_uno.mostrar_personaje()

    player_two = Jugador("Felipe", new_mage)

    player_two.mostrar_personaje()
   


if __name__== "__main__":
    main()
