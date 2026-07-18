class Mochila:

    def __init__(self):
        self._cosas = []

    # Metodo getter para mostar el contenido de la mochila
    @property
    def cosas(self):
        return self._cosas
    
    # Aqui podemos introducir una a una las cosas a la mochila
    def meter_una_sola_cosa_a_la_mochila(self, una_cosa):
        if isinstance(una_cosa, str):
            self._cosas.append(una_cosa)
        else:
            print("Please provide a valid item")

    # Este procedimiento permite introducir una sola cosa a la mochila
    def meter_una_sola_cosa_a_la_mochila(self, una_cosa):
        if isinstance(una_cosa, str):
            self._cosas.append(una_cosa)
        else:
            print("Please provide a valid item")

    # Este procedimiento permite insertar varias cosas a la mochila, notar que
    # se apoya en el metodo para meter de una en una las cosas en la mochila
    def agregrar_varias_cosas_a_la_mochila(self, cosas_a_meter_a_la_mochila):
        for una_cosa in cosas_a_meter_a_la_mochila:
            self.meter_una_sola_cosa_a_la_mochila(una_cosa)


mi_mochila = Mochila()
print(mi_mochila.cosas)			# []
mi_mochila.agregrar_varias_cosas_a_la_mochila(["Botella de Agua", "Telefono", "Paleta", "Pluma"])
print(mi_mochila.cosas)			# ["Botella de Agua", "Telefono", "Paleta", "Pluma"]