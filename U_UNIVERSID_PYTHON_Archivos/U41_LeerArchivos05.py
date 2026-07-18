try:
    archivo = open('prueba.txt', 'r')
    for linea in archivo:
        print(linea)

except Exception as e:
    print(e)

finally:
    archivo.close()
    