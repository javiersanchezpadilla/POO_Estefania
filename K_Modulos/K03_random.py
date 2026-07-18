import random as r 

print('Aleatorio entre [0, 1]', r.random())
print('Aleatorio entre [a, b]', r.uniform(-3, 7))
print('INTEGER aleatorio entre [a, b]', r.randint(-3, 9))
baraja = ['Rey', 'Joto', 'Reina', 'As']
print('Baraja:', baraja)
print('Elemento Aleatorio', r.choice(baraja))
r.shuffle(baraja)
print('Baraja mezclada ', baraja)


