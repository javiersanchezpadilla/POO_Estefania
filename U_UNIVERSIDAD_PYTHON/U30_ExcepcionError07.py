""" Podemos incluir excepciones especificas y genericas.
    Solo se deben colocar al final para que primero sean leidas las exepciones
    especificas y ya en caso de no existir ninguna coindidencia se leera la 
    excepcion generica.
"""

resultado = None
a = 10        # lo cambiamos a cadena de texto
b = 0

try:
    resultado = a / b
except ZeroDivisionError as e: 
    print(f'Ocurrió un error ZDE: {e}, {type(e)}')
except TypeError as e:
    print(f'Ocurrió un error TE: {e}, {type(e)}')
except Exception as e:
    print(f'Ocurrió un error EX: {e}, {type(e)}')


print(f'Resultado: {resultado}')
print('Continuamos...')
