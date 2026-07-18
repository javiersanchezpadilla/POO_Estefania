""" Uso de la función __bool__( ).
    Cuando usamos bool() estamos de hecho llamando
    de forma indirecta a la funcion __bool__()"""

# CÓDIGO INCOMPLETO

class CuentaDeBanco:

    def __init__(self, cuenta_dueño, cuenta_numero, saldo_inicial):
        self.cuenta_dueño = cuenta_dueño
        self.cuenta_numero = cuenta_numero
        self.saldo_inicial = saldo_inicial
        
    def depositar(self, monto):
        self.balance += monto

    def retiro_del_cajero(self, monto):
        if self.balance - monto >= 0:
            self.balance -= monto
        else:
            print('Fondos insuficientes.')

    def __bool__(self):
        return self.balance > 0


mi_cuenta = CuentaDeBanco('Nora', '123-456-789', 45692.25)

# Por defecto BOOL() y LEN() tiene asignago el valor TRUE
# veamos que sucede si no defino el metodo __bool__()

print(bool(mi_cuenta))  # sin __bool__ el resultado es TRUE

if mi_cuenta:           # nuevamente sin __bool__ el resultado es TRUE
    print('True')
else:
    print('False')

mi_cuenta.balance = 0
print(mi_cuenta.balance)    # impresion 0
print(bool(mi_cuenta))      # sin el metodo __boo__ sigue siento TRUE
