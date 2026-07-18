""" Aplicacion de __getitem__"""

class Bookshelf:

    def __init__(self):  
        #  ubicacion donde esta localizado el libro
        self.content = [[],     # 1 es el Primer nivel
                        [],     # 2 es el Segundo nivel
                        []]     # 3 es el Tercer nivel
        
    def add_book(self, book, location):
        self.content[location].append(book)

    def take_book(self, book, location):
        self.content[location].remove()

    def __getitem__(self, location):
        return self.content[location]
    

my_bookshelf = Bookshelf()

my_bookshelf.add_book('Los miserables', 0)
my_bookshelf.add_book('Orgullo y prejuicio', 0)
my_bookshelf.add_book('Frankestein', 0)

my_bookshelf.add_book('Dracula', 1)
my_bookshelf.add_book('Moby Dick', 1)
my_bookshelf.add_book('El libro vaquero',  1)

my_bookshelf.add_book('El principito', 2)
my_bookshelf.add_book('Huckleberry Finn', 2)
my_bookshelf.add_book('Kaliman', 2)

print(my_bookshelf[0])
print(my_bookshelf[1])
print(my_bookshelf[2])
