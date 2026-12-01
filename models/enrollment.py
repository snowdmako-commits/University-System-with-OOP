from dataclasses import dataclass
from models.student import Student
from models.course import Course


@dataclass
class Enrollment:

    student: Student
    course: Course

    def getInfo(self):
        return (
            f"\nStudent: {self.student.name} {self.student.surname}"
            f"\nStudent ID: {self.student.studentID}"
            f"\nCourse: {self.course.title}"
            f"\nCourse ID: {self.course.courseID}"
        )
