class Poligono:

    def __init__(self, num_lados, color):
        self.num_lados = num_lados
        self.color = color

    def describe_poligono(self):
        print(f"Este poligono tiene {self.num_lados} lados y es {self.color}.")
