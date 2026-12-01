from dataclasses import dataclass, field


@dataclass
class Course:

    courseID: str
    title: str
    teacher: object
    students: list = field(default_factory=list)

    def addStudent(self, student):
        try:
            for s in self.students:
                if s.studentID == student.studentID:
                    print("Student already enrolled.")
                    return

            self.students.append(student)
            print("Student added to course successfully.")

        except AttributeError as e:
            print(f"Error: {e}")

    def removeStudent(self, student):
        try:
            if student in self.students:
                self.students.remove(student)
                print("Student removed from course.")
            else:
                print("Student not found in course.")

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
