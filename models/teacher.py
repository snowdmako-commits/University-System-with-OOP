from models.person import Person


class Teacher(Person):

    teacherCount = 0

    def __init__(self, name, surname, age, teacherID, salary):
        super().__init__(name, surname, age)

        self.teacherID = teacherID
        self._salary = 0
        self.salary = salary

        self.courses = []

        Teacher.teacherCount += 1

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        try:
            value = float(value)

            if value <= 0:
                raise ValueError("Salary must be greater than 0!")

            self._salary = value

        except (ValueError, TypeError) as e:
            raise ValueError(f"Invalid salary: {e}")

    def addCourse(self, course):
        try:
            for c in self.courses:
                if c.courseID == course.courseID:
                    print("Teacher already has this course.")
                    return

            self.courses.append(course)
            print("Course added to teacher successfully.")

        except AttributeError as e:
            print(f"Error: {e}")

    def __str__(self):
        return (
            f"\nTeacher ID: {self.teacherID}"
            f"{super().__str__()}"
            f"\nSalary: {self.salary}"
            f"\nCourses: {len(self.courses)}"
        )

    @classmethod
    def getTeacherCount(cls):
        return cls.teacherCount
