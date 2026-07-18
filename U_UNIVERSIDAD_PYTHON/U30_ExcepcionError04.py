resultado = None
a = '10'        # lo cambiamos a cadena de texto
b = 0

try:
    resultado = a / b
except ZeroDivisionError as e:      # procesamos con ZeroDivisionError
    print(f'Ocurrio un error: {e}')


print(f'Resultado: {resultado}')
print('Continuamos...')

# ZeroDivisionError no puede procesar una error del tipo type error