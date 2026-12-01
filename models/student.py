from models.person import Person

class Student(Person):

    studentCount = 0

    def __init__(self, name, surname, age, studentID, scholarship):
        super().__init__(name, surname, age)

        self.studentID = studentID
        self.scholarship = scholarship
        self.__grades = []

        Student.studentCount += 1
