class Student:

    def __init__(self, student_id, name, age, gpa):
        self. student_id = student_id
        self.name = name
        self._age = age     # Atributo no publico
        self.gpa = gpa
        self.__raro = 100

student_nora = Student("85320443", "Nora Nav", 15, 3.96)
print(student_nora._age)
print(student_nora._Student__raro)
