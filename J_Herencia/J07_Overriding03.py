""" El concepto de overriding extiende la funcionalidad de un metodo
    permitiendo agregar nuevas funcionalidades
"""

class Backpack:

	def __init__(self):
		self.items = []

    # Este metodo tiene una funcionalidad inicial o básica
	def add_snack(self, snack):
		print("Adding a snack to this backpack...")
		self.items.append(snack)
		print(f"{snack.capitalize()} was added to the backpack successfully.")


class SchoolBackpack(Backpack):

    # Aqui aplicamos el concepto de overriding, ya que ampliamos la funcionalidad
	# agregando mas elementos antes y despues de la ejecución del método original
	def add_snack(self, snack):
		print("It's time to go to school. Let's add a snack.")
		# Aqui llamamos al metodo de la superclase
		Backpack.add_snack(self, snack)
		print("Now you backpack has these items:", self.items)


my_backpack = SchoolBackpack()
my_backpack.add_snack("Candy")