""" Procesamos el error con una clase de mayor jerarquia"""

resultado = None
a = 10        # lo cambiamos a cadena de texto
b = 0

try:
    resultado = a / b
except Exception as e:      # Exception al ser de mayor jerarquia puede
                            # procesar ambos errores
    print(f'Ocurrio un error: {e}')


print(f'Resultado: {resultado}')
print('Continuamos...')
