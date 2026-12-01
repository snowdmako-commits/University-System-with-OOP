from dataclasses import dataclass, field

@dataclass
class Course:

    courseID: str
    title: str
    teacher: object
    students: list = field(default_factory=list)

    def addStudent(self, student):
        try:
            if student not in self.students:
                self.students.append(student)
                print("Student enrolled in course successfully.")
            else:
                print("Student is already enrolled.")

        except AttributeError:
            print("Invalid student!")

    def removeStudent(self, student):
        try:
            if student in self.students:
                self.students.remove(student)
                print("Student removed from course successfully.")
            else:
                print("Student not found in this course.")

        except ValueError as e:
            print(f"Error: {e}")

    def __len__(self):
        return len(self.students)

    def __str__(self):
        return (
            f"\nCourse ID: {self.courseID}"
            f"\nTitle: {self.title}"
            f"\nTeacher: {self.teacher.name}"
            f"\nStudents: {len(self.students)}"
        )
