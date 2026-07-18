class Mochila:

    def __init__(self):
        self._contenido_mochila = []

    @property
    def cosas_mochila(self):
        return self._contenido_mochila
    
    def agrega_cosa_a_la_mochila(self, articulo):
        if isinstance(articulo, str):
            self._contenido_mochila.append(articulo)
        else:
            print('Por favor indique un articulo valido')

    def elimina_algo_de_la_mochila(self, articulo_a_borrar):
        if articulo_a_borrar in self._contenido_mochila:
            self._contenido_mochila.remove(articulo_a_borrar)
            return 1
        else:
            return 0
        
    def existe_el_articulo_en_la_mochila(self, articulo_a_buscar):
        # Regresa verdadero o falso si está o no
        return articulo_a_buscar in self._contenido_mochila

mi_mochila = Mochila()

print(mi_mochila.cosas_mochila)
mi_mochila.agrega_cosa_a_la_mochila('Lapiz')
mi_mochila.agrega_cosa_a_la_mochila('Cuaderno')
mi_mochila.agrega_cosa_a_la_mochila('Pluma')
print(mi_mochila.cosas_mochila)
# Elimina 
if mi_mochila.existe_el_articulo_en_la_mochila('Taza'):
    mi_mochila.elimina_algo_de_la_mochila('Taza')
    print('Articulo eliminado de la mochila')

print(mi_mochila.cosas_mochila)

if mi_mochila.existe_el_articulo_en_la_mochila('Lapiz'):
    mi_mochila.elimina_algo_de_la_mochila('Lapiz')
    print('Articulo eliminado de la mochila')

print(mi_mochila.cosas_mochila)
