from university import University


def main():

    university = University("My University")

    while True:
        try:
            print("""
        ===== STUDENT MANAGEMENT SYSTEM =====

        1. Add Student
        2. Add Teacher
        3. Add Course
        4. Show Students
        5. Show Teachers
        6. Show Courses
        7. Find Student
        8. Find Course
        9. Find Teacher
        10. Enroll Student
        11. Show Enrollments
        12. Remove Student
        0. Exit
        """)

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                university.addStudent()

            elif choice == "2":
                university.addTeacher()

            elif choice == "3":
                university.addCourse()

            elif choice == "4":
                university.showStudents()

            elif choice == "5":
                university.showTeachers()

            elif choice == "6":
                university.showCourses()

            elif choice == "7":
                university.findStudent()

            elif choice == "8":
                university.findCourse()

            elif choice == "9":
                university.findTeacher()

            elif choice == "10":
                university.enrollStudent()

            elif choice == "11":
                university.showEnrollments()

            elif choice == "12":
                university.removeStudent()

            elif choice == "0":
                print("Exiting program. Goodbye!")
                break

            else:
                print("Invalid choice! Try again.")

        except KeyboardInterrupt:
            print("\nProgram interrupted.")
            break

        except Exception as e:
            print(f"Unexpected error: {e}")

main()
