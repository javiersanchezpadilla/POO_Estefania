from U31_NumerosIdenticosException import NumerosIdenticosException

resultado = None

try:
    a = int(input('Primer número: '))
    b = int(input('Segundo número: '))   # hacer prueba sin convertir a entero el input
    resultado = a / b

    if a ==b:
        #raise NumerosIdenticosException('Números idénticos')
        raise ValueError('Error de Valor')

except ZeroDivisionError as e: 
    print(f'Ocurrió un error ZDE: {e}, {type(e)}')
except TypeError as e:
    print(f'Ocurrió un error TE: {e}, {type(e)}')
except Exception as e:
    print(f'Ocurrió un error EX: {e}, {type(e)}')
    # Solo en caso de que no ejecute ningun error es que se ejecuta el else
else:
    print('No se genero ningún tipo de error')
finally:
    print('FINALLY siempre se ejecuta haya o no errores')

print(f'Resultado: {resultado}')
print('Continuamos...')
