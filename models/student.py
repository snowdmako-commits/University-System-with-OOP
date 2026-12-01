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

    @property
    def grades(self):
        return self.__grades.copy()

    def getAverage(self):
        try:
            if len(self.__grades) == 0:
                return 0

            return sum(self.__grades) / len(self.__grades)

        except (TypeError, ZeroDivisionError):
            return 0

    def __str__(self):
        return (
            f"ID: {self.studentID}"
            f"{super().__str__()}"
            f"\nScholarship: {self.scholarship}"
            f"\nGrades: {self.__grades}"
            f"\nAverage: {self.getAverage():.2f}"
        )

    @classmethod
    def getStudentCount(cls):
        return cls.studentCount
