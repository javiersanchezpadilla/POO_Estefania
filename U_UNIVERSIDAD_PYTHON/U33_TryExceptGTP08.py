class Calculadora:
    def __init__(self):
        self.historial = []

    def dividir(self, a, b):
        try:
            resultado = a / b
            self.historial.append(f"{a} / {b} = {resultado}")
            return resultado
        except ZeroDivisionError:
            return "Error: División por cero"

# Usar la clase
calc = Calculadora()
print(calc.dividir(8, 2))   # Salida: 4.0
print(calc.dividir(18, 2))  # Salida: 9.0
print(calc.dividir(30, 3))  # Salida: 10.0
print(calc.dividir(2, 2))   # Salida: 1.0
print(calc.dividir(3, 0))   # Salida: Error: División por cero
print(calc.historial)       # Muestra el historial de operaciones exitosas
