valor = input('valor = ')
#valor = int(valor)
#valor = float(valor)

if isinstance(valor, str):
    print ('Es una cadena')
elif isinstance(valor, int):
    print('Es un valor entero')
elif isinstance(valor, float):
    print('Es un valor flotante')

if valor.isalpha():
    print('Es un alfanumerico')