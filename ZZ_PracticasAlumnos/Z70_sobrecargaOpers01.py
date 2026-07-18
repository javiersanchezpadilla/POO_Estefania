a = 5
b = 10
print(a + b)

a = 'Hola '
b = 'Mundo'
print(a + b)

a = [1, 2, 3, 4]
b = [6, 7, 8, 9]
print(a + b)

# La pregunta es si podemos hacer esto con un una clase y la respuesta es si
# tenemos que sobrecargar un operador
# sobrecarga del operador es cambiar su coportamiento dependiendo de los valores
# para ello se requiere sobreescribir los metodos

# OPERADORES MATEMATICOS                        OPEADORES DE COMPARACION
# Operador   Magic Method                       Operador   Magic Method
#    +       __add__(self, other)                   <       __lt__(self, other)
#    -       __sub__(self, other)                   >       __gt__(self, other)
#    *       __mul__(self, other)                   >       __gt__(self, other)
#    /       __truediv__(self, other)               <=      __le__(self, other)
#    //      __floordiv__(self, other)              >=      __ge__(self, other)
#    %       __mod__(self, other)                   ==      __eq__(self, other)
#    **      __pow__(self, other)                   !=      __ne__(self, other)


# OPERADORES COMPUESTOS                         OPERADORES UNARIOS (cuando trabajamos con un solo operando)
# Operador   Magic Method                       Operador   Magic Method
#    -=      __isub__(self, other)                  -       __neg__(self, other)
#    +=      __iadd__(self, other)                  +       __pos__(self, other)
#    *=      __imul__(self, other)                  ~       __invert__(self, other) (es la tilde)
#    /=      __idiv__(self, other)
#    //=     __ifloordiv__(self, other)
#    %=      __imod__(self, other)
#    **=     __ipow__(self, other)
  