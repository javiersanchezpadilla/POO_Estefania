class NumeroMagico:
    def __init__(self, valor):
        self.valor = valor

    def __neg__(self):
        return NumeroMagico(-self.valor)

    def __invert__(self):
        return NumeroMagico(~self.valor)

    def __str__(self):
        return str(self.valor)

# Ejemplo de uso
numero = NumeroMagico(5)
print(f"Número original: {numero}")  # Salida: Número original: 5

negado = -numero  # Llama a numero.__neg__()
print(f"Número negado: {negado}")  # Salida: Número negado: -5

invertido = ~numero  # Llama a numero.__invert__()
print(f"Número invertido: {invertido}")  # Salida: Número invertido: -6

valor_booleano = True
negacion_logica = not valor_booleano
print(f"Negación lógica de {valor_booleano}: {negacion_logica}") # Salida: Negación lógica de True: False

valor_booleano = False
negacion_logica = not valor_booleano
print(f"Negación lógica de {valor_booleano}: {negacion_logica}") # Salida: Negación lógica de False: True