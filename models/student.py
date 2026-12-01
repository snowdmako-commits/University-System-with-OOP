from models.person import Person

class Student(Person):

    studentCount = 0

    def __init__(self, name, surname, age, studentID, scholarship):
        super().__init__(name, surname, age)

        self.studentID = studentID
        self.scholarship = scholarship
        self.__grades = []

        Student.studentCount += 1

    def addGrade(self, grade):
        try:
            grade = float(grade)

            if 0 <= grade <= 100:
                self.__grades.append(grade)
                print("Grade added successfully.")
            else:
                print("Grade must be between 0 and 100.")

        except ValueError:
            print("Invalid grade! Enter a number.")