P = '🟩'             # P = Piso
M = '🧱'            # M = Muro
H = '🐞'            # H = Heroe
T = '🪙'            # T = Tesoro
Y = '🔑'            # Y = LLave


mapa02 =  [ [M,M,M,M,M,M,M,M,M,M],
            [M,H,P,P,M,P,P,P,P,P],
            [M,P,M,P,P,M,M,M,M,M],
            [M,P,M,P,P,M,P,T,P,M],
            [M,P,M,P,P,M,P,M,P,M],
            [M,P,P,P,P,P,P,P,P,M],
            [M,Y,M,M,M,M,P,M,M,M],
            [M,P,P,P,P,M,Y,P,P,M],
            [M,M,M,M,M,M,M,M,M,M]]

for fila in mapa02:
    for columna in fila:
        print(columna, end='')
    print()
