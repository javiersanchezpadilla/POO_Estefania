class Calculadora:
    def dividir(self, dividendo, divisor):
        try:
            if divisor == 0:
                raise ZeroDivisionError("No se puede dividir por cero.")
            resultado = dividendo / divisor
            return resultado
        except ZeroDivisionError as e:
            print(f"¡Error de cálculo! {e}")
            return None
        except TypeError:
            print("¡Error! Los operandos deben ser números.")
            return None
        finally:
            print(f"Operación de división intentada: {dividendo} / {divisor}")

# Crear una instancia de la clase Calculadora
mi_calculadora = Calculadora()

# Realizar algunas divisiones
resultado1 = mi_calculadora.dividir(10, 2)
print(f"Resultado 1: {resultado1}")
print(type(resultado1))

resultado2 = mi_calculadora.dividir(5, 0)
print(f"Resultado 2: {resultado2}")

resultado3 = mi_calculadora.dividir("a", 5)
print(f"Resultado 3: {resultado3}")

resultado4 = mi_calculadora.dividir(8, 4)
print(f"Resultado 4: {resultado4}")
