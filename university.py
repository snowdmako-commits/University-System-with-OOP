from models.student import Student
from models.teacher import Teacher
from models.course import Course
from models.enrollment import Enrollment

class University:

    def __init__(self, name):
        self.name = name

        self.students = []
        self.teachers = []
        self.courses = []
        self.enrollments = []
      
    @staticmethod
    def getText(message):
        while True:
            try:
                value = input(message).strip()

                if not value:
                    raise ValueError("Field cannot be empty!")

                return value

            except ValueError as e:
                print(e)

    @staticmethod
    def getInt(message):
        while True:
            try:
                value = int(input(message))

                if value <= 0:
                    raise ValueError("Value must be greater than 0!")

                return value

            except ValueError:
                print("Please enter a valid positive integer!")

    @staticmethod
    def getFloat(message):
        while True:
            try:
                value = float(input(message))

                if value < 0:
                    raise ValueError("Value cannot be negative!")

                return value

            except ValueError:
                print("Please enter a valid number!")
