""" TODO LO QUE TRABAJAMOS EN PYTHON EN UN OBJETO """

print(object)                               # True
print(isinstance(5, object))                # True
print(isinstance([1, 5, 2, 6], object))     # True
print(isinstance((1, 5, 2, 6), object))     # True
print(isinstance("Hello, World!", object))  # True
print(isinstance({"a": 5, "b": 6}, object)) # True
print(isinstance(False, object))            # True
print(isinstance(True, object))             # True

def f(x):
    return x * 2
    

print(isinstance(f, object))                # True

class Movie:

    def __init__(self, title):
        self.title = title


print(isinstance(Movie, object))            # True