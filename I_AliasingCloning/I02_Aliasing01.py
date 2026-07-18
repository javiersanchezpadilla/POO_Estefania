""" El tema de aliasing se refiere al hecho de que dos etiquetas hacen referencia
    al mismo objeto en memoria, por loque puedo usar una etiqueta u otra y afectaran
    mismo objeto, esto es riesgoso porque puede sser una fuente de errores al no 
    identificar que son el mismo objeto y pensar que son objetos distintos
"""


class Circle:

    def __init__(self, radius):
        self.radius = radius

    
my_circle = Circle(4)
your_circle = my_circle

print('Antes de:')
print(my_circle.radius)         # 4
print(your_circle.radius)       # 4

print(my_circle is your_circle)
your_circle.radius = 18

print('Despues de:')
print(my_circle.radius)         # 18
print(your_circle.radius)       # 18