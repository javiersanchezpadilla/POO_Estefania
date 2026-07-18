""" Valores inesperados
    Cuando hacemos lo que declaramos en el código obtenemos que apuntan ala misma
    dirección de memoria, esto es porque los valores entre -5 y 256 se mantienen 
    en un arreglo fijo, entonce lo que hacemos es solo reutilziar los mismos valores 
    Lo anterior quiere decir que cualquier valor entre -5 y 256 apuntaran al mismo objeto
    aunque esto tiene que ver con el entorno de desarrollo por ejemplo Pycharm toma todos 
    los enteror como el mismo objeto, Visual Studio Code igual, pero hay editores
    que limitan solo al rango entre -5 y 256 """

a = -60
b = -60

print(a is b)

a = "H"
b = "H"
print(a is b)