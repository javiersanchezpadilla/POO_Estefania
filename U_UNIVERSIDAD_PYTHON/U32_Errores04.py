class ProcesadorNumerico:
    def sumar_listas(self, lista1, lista2):
        resultado = []
        try:
            if len(lista1) != len(lista2):
                raise ValueError("Las listas deben tener la misma longitud para la suma.")
            for i in range(len(lista1)):
                try:
                    resultado.append(lista1[i] + lista2[i])
                except TypeError:
                    print(f"¡Advertencia! En la posición {i}, los elementos no son numéricos y no se pueden sumar.")
                    resultado.append(None)  # O algún otro valor por defecto
            return resultado
        except ValueError as ve:
            print(f"¡Error al sumar listas! {ve}")
            return None
        except TypeError:
            print("¡Error! Las entradas deben ser listas.")
            return None
        finally:
            print("Intento de sumar las listas completado.")

    def dividir_elementos(self, lista, divisor):
        resultados = []
        try:
            if not isinstance(divisor, (int, float)):
                raise TypeError("El divisor debe ser un número.")
            for elemento in lista:
                try:
                    resultados.append(elemento / divisor)
                except TypeError:
                    print(f"¡Advertencia! El elemento '{elemento}' no es numérico y no se puede dividir.")
                    resultados.append(None) # O algún otro valor por defecto
                except ZeroDivisionError:
                    print("¡Advertencia! Se intentó dividir por cero. El resultado será None.")
                    resultados.append(None)
            return resultados
        except TypeError as te:
            print(f"¡Error al dividir elementos! {te}")
            return None
        except Exception as e:
            print(f"¡Error inesperado al dividir elementos: {e}")
            return None
        finally:
            print("Intento de dividir los elementos completado.")

# Ejemplo de uso
procesador = ProcesadorNumerico()

lista_a = [1, 2, 3]
lista_b = [4, 5, 6]
suma = procesador.sumar_listas(lista_a, lista_b)
print(f"Suma de las listas: {suma}\n")

lista_c = [10, 20, "a", 40]
lista_d = [1, 2, 3, 4]
suma_invalida = procesador.sumar_listas(lista_c, lista_d)
print(f"Suma de listas con error de longitud: {suma_invalida}\n")

lista_e = [10, 20, 30, 40]
division = procesador.dividir_elementos(lista_e, 2)
print(f"División de la lista por 2: {division}\n")

# lista_f = [5, "b", 10, 0]
# division_errores = procesador.dividir_elementos(lista_f, 2)
# print(f"División de la lista con errores: {division_errores}\n")

# division_por_cero = procesador.dividir_elementos(lista_e, 0)
# print(f"División por cero: {division_por_cero}\n")