""" El trabajar con valores mutables representa un riesto al poder generar
    comportamientos no deseados en nuestro código
"""

def suma_valores_absolutos(seq):
    for i in range(len(seq)):
        # Este es un error, ya que va a cambiar los valores de la lista
        seq[i] = abs(seq[i])
    return sum(seq)


values = [-5, -6, -7, -8]
print('Valores antes:', values)
resultado = suma_valores_absolutos(values)
print('Valores despues:', values)