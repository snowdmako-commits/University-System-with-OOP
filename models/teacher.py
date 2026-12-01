from models.person import Person

class Teacher(Person):

    teacherCount = 0

    def __init__(self, name, surname, age, teacherID, salary):
        super().__init__(name, surname, age)

        self.teacherID = teacherID
        self._salary = salary
        self.courses = []

        Teacher.teacherCount += 1



