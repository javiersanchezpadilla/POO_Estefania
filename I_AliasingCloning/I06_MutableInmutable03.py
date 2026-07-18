# Este es un ejemplo del riesgo de MUTACIÓN
# def elimina_valores_pares(diccionario):
#     for key, valor in diccionario.items():
#         if valor % 2 == 0:
#             del diccionario[key]


# my_diccionari = {"a":1, "b":2, "c":3, "d":4}
# elimina_valores_pares(my_diccionari)

my_tuple = ({"a": 2, "b": 4}, {"c": 5, "d": 7})
print(my_tuple)
my_tuple[0]["b"] = 15
print(my_tuple)