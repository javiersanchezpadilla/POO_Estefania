class Teacher:

    def __init__(self, full_name, teacher_id):
        self.full_name = full_name
        self.teacher_id = teacher_id
        

    def welcome_students(self):
        print(f"Welcome to class!! I'm your techer, my name is {self.full_name}")


class ScienceTeacher(Teacher):

    def welcome_students(self):
        print("Science is amazing")
        # Reemplazamos esta parte del código repetido y en su lugar llamamos al metoto
        # de la superclase

        # print(f"Welcome to class!! I'm your techer, my name is {self.full_name}")

        Teacher.welcome_students(self)  # Forma uno mediante el nombre de la superclase
        super().welcome_students()      # mediante el uso de la funcion super()


my_science_teacher = ScienceTeacher('Javier Snahcez', 'S342344')
my_science_teacher.welcome_students()