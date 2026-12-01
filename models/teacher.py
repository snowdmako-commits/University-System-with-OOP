from models.person import Person

class Teacher(Person):

    teacherCount = 0

    def __init__(self, name, surname, age, teacherID, salary):
        super().__init__(name, surname, age)

        self.teacherID = teacherID
        self._salary = salary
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
                raise ValueError("Salary must be greater than 0.")

            self._salary = value

        except (ValueError, TypeError) as e:
            print(f"Error: {e}")


