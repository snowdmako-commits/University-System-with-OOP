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

    def addStudent(self):
        try:
            name = self.getText("Enter name: ")
            surname = self.getText("Enter surname: ")
            age = self.getInt("Enter age: ")
            studentID = self.getText("Enter student ID: ")
            scholarship = self.getFloat("Enter scholarship: ")

            if any(s.studentID == studentID for s in self.students):
                raise ValueError("Student ID already exists!")

            student = Student(name, surname, age, studentID, scholarship)
            self.students.append(student)
            print("Student added successfully.")

        except (ValueError, TypeError) as e:
            print(f"Error: {e}")

    def addTeacher(self):
        try:
            name = self.getText("Enter name: ")
            surname = self.getText("Enter surname: ")
            age = self.getInt("Enter age: ")
            teacherID = self.getText("Enter teacher ID: ")
            salary = self.getFloat("Enter salary: ")

            if salary <= 0:
                raise ValueError("Salary must be greater than 0!")

            for teacher in self.teachers:
                  if teacher.teacherID == teacherID:
                      raise ValueError("Teacher ID already exists!")

            teacher = Teacher(name, surname, age, teacherID, salary)
            self.teachers.append(teacher)
            print("Teacher added successfully.")

        except (ValueError, TypeError) as e:
            print(f"Error: {e}")

    def addCourse(self):
        try:
            if not self.teachers:
                print("Add a teacher first!")
                return

            courseID = self.getText("Enter course ID: ")
            title = self.getText("Enter course title: ")

            for teacher in self.teachers:
                if teacher.teacherID == teacherID:
                    raise ValueError("Teacher ID already exists!")

            self.showTeachers()
            teacherID = self.getText("Enter teacher ID: ")

            teacher = None

            for t in self.teachers:
                if t.teacherID == teacherID:
                    teacher = t
                    break

            if teacher is None:
                raise ValueError("Teacher not found!")

            course = Course(courseID, title, teacher)

            self.courses.append(course)
            teacher.addCourse(course)

            print("Course added successfully.")

        except (ValueError, TypeError) as e:
            print(f"Error: {e}")

    def showStudents(self):
        try:
            if not self.students:
                print("Student list is empty!")
                return

            print("\n===== STUDENTS =====")

            for student in self.students:
                print(student)
                print("-" * 30)

        except (AttributeError, TypeError) as e:
            print(f"Error: {e}")

    def showTeachers(self):
        try:
            if not self.teachers:
                print("Teacher list is empty!")
                return

            print("\n===== TEACHERS =====")

            for teacher in self.teachers:
                print(teacher)
                print("-" * 30)

        except (AttributeError, TypeError) as e:
            print(f"Error: {e}")

    def showCourses(self):
        try:
            if not self.courses:
                print("Course list is empty!")
                return

            print("\n===== COURSES =====")

            for course in self.courses:
                print(course)
                print("-" * 30)

        except (AttributeError, TypeError) as e:
            print(f"Error: {e}")

    def findStudent(self):
        try:
            studentID = self.getText("Enter student ID: ")

            student = None

            for s in self.students:
                if s.studentID == studentID:
                    student = s
                    break

            if student is None:
                raise ValueError("Student not found!")

            print(student)
            return student

        except ValueError as e:
            print(f"Error: {e}")
            return None

    def findTeacher(self):
        try:
            teacherID = self.getText("Enter teacher ID: ")

            teacher = None

            for t in self.teachers:
                if t.teacherID == teacherID:
                    teacher = t
                    break

            if teacher is None:
                raise ValueError("Teacher not found!")

            print(teacher)
            return teacher

        except ValueError as e:
            print(f"Error: {e}")
            return None

    def findCourse(self):
        try:
            courseID = self.getText("Enter course ID: ")

            course = None

            for c in self.courses:
                if c.courseID == courseID:
                    course = c
                    break
                      
            if course is None:
                raise ValueError("Course not found!")

            print(course)
            return course

        except ValueError as e:
            print(f"Error: {e}")
            return None

    def enrollStudent(self):
        try:
            if not self.students or not self.courses:
                print("You need students and courses first!")
                return

            studentID = self.getText("Enter student ID: ")
            courseID = self.getText("Enter course ID: ")

            student = None

            for s in self.students:
                if s.studentID == studentID:
                    student = s
                    break

            course = None
                
            for c in self.courses:
                if c.courseID == courseID:
                    course = c
                    break

            if student is None:
                raise ValueError("Student not found!")

            if course is None:
                raise ValueError("Course not found!")

            if student in course.students:
                raise ValueError("Student already enrolled!")

            course.addStudent(student)

            enrollment = Enrollment(student, course)
            self.enrollments.append(enrollment)

            print("Enrollment created successfully.")

        except (ValueError, TypeError) as e:
            print(f"Error: {e}")

    def showEnrollments(self):
        try:
            if not self.enrollments:
                print("Enrollment list is empty!")
                return

            print("\n===== ENROLLMENTS =====")

            for enrollment in self.enrollments:
                print(enrollment.getInfo())
                print("-" * 30)

        except (AttributeError, TypeError) as e:
            print(f"Error: {e}")

    def removeStudent(self):
        try:
            studentID = self.getText("Enter student ID: ")

            student = None
            
            for s in self.students:
                if s.studentID == studentID:
                    student = s
                    break

            if student is None:
                raise ValueError("Student not found!")

            for course in self.courses:
                if student in course.students:
                    course.removeStudent(student)

            for enrollment in self.enrollments.copy():
                if enrollment.student == student:
                    self.enrollments.remove(enrollment)

            self.students.remove(student)
            Student.studentCount -= 1

            print("Student removed successfully.")

        except ValueError as e:
            print(f"Error: {e}")

    
