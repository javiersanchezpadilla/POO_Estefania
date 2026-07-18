
# ¿El diccionario al que hace referencia la variable "a" 
# está mutado en este código?

a = {"Nora": 55, "Gino": 30}
b = a.copy()
 
print(a is b) # False
 
b["Gino"] = 0
 
# Is the dictionary mutated?
print(a)