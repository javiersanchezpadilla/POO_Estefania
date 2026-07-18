resultado = None

try:
    a = int(input('Primer número: '))
    b = int(input('Segundo número: '))   # hacer prueba sin convertir a entero el input
    resultado = a / b

except ZeroDivisionError as e: 
    print(f'Ocurrió un error ZDE: {e}, {type(e)}')
except TypeError as e:
    print(f'Ocurrió un error TE: {e}, {type(e)}')
except Exception as e:
    print(f'Ocurrió un error EX: {e}, {type(e)}')


print(f'Resultado: {resultado}')
print('Continuamos...')