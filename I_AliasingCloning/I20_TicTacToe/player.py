""" Vamos a tener dos tipos de jugadores un jugador humano, que va a interactuar 
    con el juego a través de la entrada del usuario y un jugador de la computadora 
    que va a seleccionar una posición aleatoria en el tablero para hacer el 
    movimiento.                 HUMAN   COMPUTER
"""
import random
from move import Move

class Player:

    PLAYER_MARKER = "X"
    COMPUTER_MARKER = "O"

    def __init__(self, is_human=True):
        self._is_human = is_human

        if is_human:
            self._marker = Player.PLAYER_MARKER
        else:
            self._marker = Player.COMPUTER_MARKER

    @property
    def if_human(self):
        return self._is_human
    
    @property
    def marker(self):
        return self._marker
    
    def get_move(self):
        if self._is_human:
            return self.get_human_move()
        else:
            return self.get_computer_move()
        
    def get_human_move(self):
        while True:
            user_input = int(input("Por favor ingresa tu movimiento (1-9): "))

            # PAra evitar el error debemos importar la clase Move 
            move = Move(user_input)
            if move.is_valid():
                break
            else:
                print("Por favor introduzca un valor entre 1 y 9 ")
        return move
    
    def get_computer_move(self):
        random_choice = random.choice(list(range(1,10)))
        move = Move(random_choice)
        print("Movimiento de la computadora (1-9):", move.value)
        return move
    

if __name__ == '__main__':
    print('Movimientos del humano')
    player = Player()       # Human player
    print(player._is_human)
    print(player.marker)
    move = player.get_move()
    print(move.value)

    print('Movimientos de la computadora')
    player2 = Player(False)
    print(player2._is_human)
    print(player2.marker)
    move = player2.get_move()
    print(move.value)
