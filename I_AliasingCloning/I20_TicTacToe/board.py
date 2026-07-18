"""
    Indices      0     1     2
            Col1  Col2  Col3
    0  row1  |  1  |  2  |  3  |
    1  row2  |  4  |  5  |  6  |
    2  row3  |  7  |  8  |  9  |

    [[], [], []] Estas seran las filas y columnas de nuestro tablero
    [[0, 0, 0], [0, 0, 0], [0, 0, 0]] Esto no lo vera el usuario

 """

class Board:

    def __init__(self):
        self.game_board = [[0, 0, 0], 
                           [0, 0, 0], 
                           [0, 0, 0]]