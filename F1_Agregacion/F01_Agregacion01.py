class Vehicle:

    def __init__(self, color, licence_plate, is_electric):
        self.color = color
        self.licence_plate = licence_plate
        self.is_electric = is_electric

    def show_license_plate(self):
        print(self.licence_plate)

    def show_info(self):
        print("My vehicle:")
        print(f"Color: {self.color}")
        print(f"License plate: {self.licence_plate}")
        print(f"Electric: {self.is_electric}")


class Employee:

    def __init__(self, name, unCarro):
        self.name = name
        self.unCarro = unCarro
        
    def show_vehicle_info(self):
        self.unCarro.show_info()


# podemos especificar el nombre del argumento con el parametro para hacerlo mas
# explicito en este case el argumento is_electric=False le da mas sentido
miCarrito = Vehicle("White", "XYZ 123", is_electric=False)
unEmpleaqdo = Employee("Jorge", miCarrito)

print(unEmpleaqdo.name)
print(unEmpleaqdo.unCarro)
unEmpleaqdo.show_vehicle_info()

# Llamando atributos indirectamente
print(unEmpleaqdo.unCarro.color)
print(unEmpleaqdo.unCarro.licence_plate)
print(unEmpleaqdo.unCarro.is_electric)

# Llamando metodos de forma indirecta
unEmpleaqdo.unCarro.show_license_plate()
