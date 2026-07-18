class Calcular:
    ''' Función que permite a partir de dos valores realizar operaciones
        como suma, resta, multiplicacion, division, operador modulo, 
        división a piso y elevar un exponente '''

    def __init__(self, valor1, valor2):
        self._v1 = valor1
        self._v2 = valor2

    # Asignamos una propiedad al atributo no público _v1, la propiedad se llama valor1
    # A traves de la propiedad "valor1" mostramos el valor del atributo no público _v1
    @property
    def valor1(self):
        return self._v1
    
    # Declaramos el setter
    @valor1.setter
    def valor1(self, new_valor):
        if isinstance(new_valor, int):
            self._v1 = new_valor

    # Asignamos una propiedad al atributo no público _v2, la propiedad se llama valor2
    # A traves de la propiedad "valor2" mostramos el valor del atributo no público _v2
    @property
    def valor2(self):
        return self._v2
    
    @valor2.setter
    def valor2(self, new_valor):
        if isinstance(new_valor, int):
            self._v2 = new_valor

    def suma(self):
        return self._v1 + self._v2
    
    def resta(self):
        return self._v1 - self._v2
    
    def multiplica(self):
        return self._v1 * self._v2
    
    def divide(self):
        return self._v1 / self._v2
    
    def modulo(self):
        return self._v1 % self._v2
    
    def div_piso(self):
        return self._v1 // self._v2
    
    def potencia(self):
        return self._v1 ** self._v2


def realiza_operaciones(mi_objeto):
    opcion = 0
    while opcion != 9:
        print('\n\n')
        print('*************************************')
        print('**      SELECCIONE UNA OPCION      **')
        print('*************************************')
        print(f'1) Cambiar los valores valor1 = {mi_objeto.valor1}, valor2 = {mi_objeto.valor2}')
        print(f'2) Sumar {mi_objeto.valor1} + {mi_objeto.valor2}')
        print(f'3) Restar {mi_objeto.valor1} - {mi_objeto.valor2}')
        print(f'4) Multiplicar {mi_objeto.valor1} * {mi_objeto.valor2}')
        print(f'5) Dividir {mi_objeto.valor1} / {mi_objeto.valor2}')
        print(f'6) Modulo {mi_objeto.valor1} % {mi_objeto.valor2}')
        print(f'7) Division a piso {mi_objeto.valor1} // {mi_objeto.valor2}')
        print(f'8) Potencia {mi_objeto.valor1} elevado a la {mi_objeto.valor2}')
        print('9) Salir\n')
        opcion = int(input('         Opcion : --> '))
        if opcion == 1:
            print('\n\n\nFAVOR DE INDICAR LOS NUEVOS VALORES PARA VALOR1 Y VALOR2')
            mi_objeto.valor1 = int(input('Valor1 = '))
            mi_objeto.valor2 = int(input('Valor2 = '))
        elif opcion == 2:
            print(f'{mi_objeto.valor1} + {mi_objeto.valor2} = {mi_objeto.suma()}')
        elif opcion == 3:
            print(f'{mi_objeto.valor1} - {mi_objeto.valor2} = {mi_objeto.resta()}')
        elif opcion == 4:
            print(f'{mi_objeto.valor1} * {mi_objeto.valor2} = {mi_objeto.multiplica()}')
        elif opcion == 5:
            print(f'{mi_objeto.valor1} / {mi_objeto.valor2} = {mi_objeto.divide5()}')
        elif opcion == 6:
            print(f'{mi_objeto.valor1} % {mi_objeto.valor2} = {mi_objeto.modulo()}')
        elif opcion == 7:
            print(f'{mi_objeto.valor1} // {mi_objeto.valor2} = {mi_objeto.div_piso()}')
        elif opcion == 8:
            print(f'{mi_objeto.valor1} ** {mi_objeto.valor2} = {mi_objeto.potencia()}')


c1 = Calcular(20, 3)
realiza_operaciones(c1)
print(c1.valor1)
print(c1.valor2)