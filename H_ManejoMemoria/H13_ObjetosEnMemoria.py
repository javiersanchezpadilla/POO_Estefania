class Venta:

    def __init__(self, monto_venta):
        self.monto_venta = monto_venta


def acumula_total_ventas(lista_de_ventas):
    total_ventas = 0
    for venta in lista_de_ventas:
        total_ventas += venta.monto_venta

    return total_ventas

ventas_enero = [Venta(400), Venta(345), Venta(45)]
print(acumula_total_ventas(ventas_enero))
