class Calculadora:
 
   def sumar(self, a, b):
       print(a + b)		# Regresa resultado y None
 
   def multiplicar(self, a, b):
       return a * b


dato = Calculadora()

dato.sumar(10, 20)
print(dato.multiplicar(2, 3))

texto = "  Hola, mundo!  "
resultado = texto.strip().upper().split()
print(resultado)

Calculadora.sumar(dato, 11, 10)