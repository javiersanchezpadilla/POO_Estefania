class Movie:

    def __init__(self, title, rating):
        self._title = title
        self.rating =rating
        
    def get_title(self):
        return self._title
    

my_movie = Movie('La india Maria', 4.9)
print(my_movie.get_title())