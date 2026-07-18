class Movie:

    def __init__(self, title, rating):
        self.title = title
        self._rating = rating

    @property
    def rating(self):
        print("Estoy en el setter")
        return self._rating
    
    @rating.setter 
    def rating(self, new_rating):
        print("Calling the setter")
        if isinstance(new_rating, float) and  1.0 <= new_rating <= 5.0:
            self._rating = new_rating
        else:
            print("Please enter a valid rating")
    

my_movie = Movie("Titanic", 4.3)
print(my_movie.rating)

my_movie.rating = 4.5
print(my_movie.rating)