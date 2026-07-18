def dividir(a, b):
    try:
        resultado = a / b
        print(f"El resultado de {a} / {b} es: {resultado}")
    except ZeroDivisionError:
        print("¡Error! No se puede dividir por cero.")
    except TypeError:
        print("¡Error! Los operandos deben ser números.")
    else:
        print("La división se realizó con éxito.")
    finally:
        print("Fin de la operación de división.")

dividir(10, 2)
dividir(5, 0)
dividir("a", 5)