class Fraccion:
    def __init__(self, numerador, denominador):
        self.numerador = numerador
        self.denominador = denominador

    def __str__(self):
        return f"{self.numerador}/{self.denominador}"

    def __add__(self, otra_fraccion):
        nuevo_numerador = (self.numerador * otra_fraccion.denominador) + (otra_fraccion.numerador * self.denominador)
        nuevo_denominador = self.denominador * otra_fraccion.denominador
        return Fraccion(nuevo_numerador, nuevo_denominador)


# Ejemplo de uso
fraccion1 = Fraccion(1, 2)
fraccion2 = Fraccion(1, 4)

suma = fraccion1 + fraccion2
print(fraccion1,'+',fraccion2,'=',suma)
print(suma)  # Salida: 6/8