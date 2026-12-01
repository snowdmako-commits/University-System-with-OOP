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

            for student in self.students:
                if student.studentID == studentID:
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
            if len(self.teachers) == 0:
                print("Add a teacher first!")
                return

            courseID = self.getText("Enter course ID: ")
            title = self.getText("Enter course title: ")

            for course in self.courses:
                if course.courseID == courseID:
                    raise ValueError("Course ID already exists!")

            self.showTeachers()

            teacherID = self.getText("Enter teacher ID: ")

            selectedTeacher = None

            for teacher in self.teachers:
                if teacher.teacherID == teacherID:
                    selectedTeacher = teacher
                    break

            if selectedTeacher is None:
                raise ValueError("Teacher not found!")

            course = Course(courseID,title,selectedTeacher)

            self.courses.append(course)
            selectedTeacher.addCourse(course)

            print("Course added successfully.")

        except (ValueError, TypeError) as e:
            print(f"Error: {e}")




    def showStudents(self):
        try:
            if len(self.students) == 0:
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
            if len(self.teachers) == 0:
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
            if len(self.courses) == 0:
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

            foundStudent = None

            for student in self.students:
                if student.studentID == studentID:
                    foundStudent = student
                    break

            if foundStudent is None:
                raise ValueError("Student not found!")

            print(foundStudent)
            return foundStudent

        except ValueError as e:
            print(f"Error: {e}")
            return None




    def findTeacher(self):
        try:
            teacherID = self.getText("Enter teacher ID: ")

            foundTeacher = None

            for teacher in self.teachers:
                if teacher.teacherID == teacherID:
                    foundTeacher = teacher
                    break

            if foundTeacher is None:
                raise ValueError("Teacher not found!")

            print(foundTeacher)
            return foundTeacher

        except ValueError as e:
            print(f"Error: {e}")
            return None




    def findCourse(self):
        try:
            courseID = self.getText("Enter course ID: ")

            foundCourse = None

            for course in self.courses:
                if course.courseID == courseID:
                    foundCourse = course
                    break

            if foundCourse is None:
                raise ValueError("Course not found!")

            print(foundCourse)
            return foundCourse

        except ValueError as e:
            print(f"Error: {e}")
            return None




    def enrollStudent(self):
        try:
            if len(self.students) == 0:
                print("Add a student first!")
                return

            if len(self.courses) == 0:
                print("Add a course first!")
                return

            studentID = self.getText("Enter student ID: ")
            courseID = self.getText("Enter course ID: ")

            selectedStudent = None
            selectedCourse = None

            for student in self.students:
                if student.studentID == studentID:
                    selectedStudent = student
                    break

            for course in self.courses:
                if course.courseID == courseID:
                    selectedCourse = course
                    break

            if selectedStudent is None:
                raise ValueError("Student not found!")

            if selectedCourse is None:
                raise ValueError("Course not found!")

            for enrollment in self.enrollments:
                if (
                    enrollment.student == selectedStudent
                    and enrollment.course == selectedCourse
                ):
                    raise ValueError("Student already enrolled!")

            selectedCourse.addStudent(selectedStudent)

            enrollment = Enrollment(selectedStudent,selectedCourse)

            self.enrollments.append(enrollment)

            print("Enrollment created successfully.")

        except (ValueError, TypeError) as e:
            print(f"Error: {e}")




    def showEnrollments(self):
        try:
            if len(self.enrollments) == 0:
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

            foundStudent = None

            for student in self.students:
                if student.studentID == studentID:
                    foundStudent = student
                    break

            if foundStudent is None:
                raise ValueError("Student not found!")

            for course in self.courses:
                if foundStudent in course.students:
                    course.removeStudent(foundStudent)

            for enrollment in self.enrollments.copy():
                if enrollment.student == foundStudent:
                    self.enrollments.remove(enrollment)

            self.students.remove(foundStudent)

            Student.studentCount -= 1

            print("Student removed successfully.")

        except ValueError as e:
            print(f"Error: {e}")




    def showCounts(self):
        print("\n===== UNIVERSITY STATISTICS =====")
        print(f"Total Students: {Student.getStudentCount()}")
        print(f"Total Teachers: {Teacher.getTeacherCount()}")       
        print(f"Total Courses: {len(self.courses)}")
        print(f"Total Enrollments: {len(self.enrollments)}")
