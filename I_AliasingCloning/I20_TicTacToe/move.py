
class Move:
    """ Cada movimiento va a tener un valor en particular cada celda concreta del 
        tablero tiene un numero que la identifica del 1 al 9 

                    Col.0   Col.1  Col.2
        
                        | 1 | 2 | 3 |       Fila 0
                        | 4 | 5 | 6 |       Fila 1
                        | 7 | 8 | 9 |       Fila 2
    """

    def __init__(self, value):
        self._value = value

    @property
    def value(self):
        return self._value

    # devolvera True si el movimiento es valido o False si no es valido
    def is_valid(self):
        return 1 <= self._value <= 9
    
    def get_row(self):
        if self._value in (1, 2, 3):
            return 0                    # Primer renglon
        elif self._value in (4, 5, 6):
            return 1                    # Segundo renglon
        else:
            return 2                    # Tercer renglon
        
    def get_column(self):
        if self._value in (1, 4, 7):
            return 0                    # Primer columna
        elif self._value in (2, 5, 8):
            return 1                    # Segunda columna
        else:
            return 2                    # Tercer columna


# Indices      0     1     2
#            Col1  Col2  Col3
#  0  row1  |  1  |  2  |  3  |
#  1  row2  |  4  |  5  |  6  |
#  2  row3  |  7  |  8  |  9  |
 
if __name__ == '__main__':
    move = Move(12)
    print(move.value)
    print(move.is_valid())
