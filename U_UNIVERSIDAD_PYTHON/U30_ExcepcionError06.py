""" Procesamos los errores de forma especifica."""

resultado = None
a = 10        # lo cambiamos a cadena de texto
b = 0

try:
    resultado = a / b
except ZeroDivisionError as e: 
    print(f'Ocurrió un error: {e}')
except TypeError as e:
    print(f'Ocurrió un error {e}')

print(f'Resultado: {resultado}')
print('Continuamos...')
