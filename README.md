# 🎓 Student Management System

## 📌 About the Project

Student Management System is a Python-based console application designed to manage students, teachers, courses, and enrollments in a university.

This project is developed using Object-Oriented Programming (OOP) concepts and Python features.

## ✨ Features

- 👨‍🎓 Add Student
- 👨‍🏫 Add Teacher
- 📚 Add Course
- 📋 Show All Students
- 📋 Show All Teachers
- 📋 Show All Courses
- 🔍 Find Student
- 🔍 Find Teacher
- 🔍 Find Course
- 📝 Enroll Student in a Course
- 📑 Show All Enrollments
- ❌ Remove Student
- 📊 Show University Statistics

## 📁 Project Structure

```text
StudentManagement/
│
├── 📂 models/
│   ├── __init__.py
│   ├── person.py
│   ├── student.py
│   ├── teacher.py
│   ├── course.py
│   └── enrollment.py
│
├── university.py
├── main.py
└── README.md
```

## 🛠️ Technologies Used

- 🐍 Python 3
- 📦 Dataclasses
- 🧩 Object-Oriented Programming (OOP)

## 💡 OOP Concepts

This project demonstrates the following concepts:

- **Inheritance:** Student and Teacher inherit from the Person class.
- **Encapsulation:** Private attributes and properties are used to protect data.
- **Polymorphism:** Classes can implement their own methods.
- **Class Methods:** Used to track the total number of students and teachers.
- **Static Methods:** Used for input validation.
- **Property and Setter:** Used to access and validate attributes.
- **Dataclasses:** Used for Course and Enrollment classes.
- **Composition:** University manages students, teachers, courses, and enrollments.

## ⚙️ Installation and Usage

**1. Clone the repository**

```bash
git clone YOUR_REPOSITORY_URL
```

**2. Open the project folder**

```bash
cd StudentManagement
```

**3. Run the application**

```bash
python main.py
```

## 🛡️ Error Handling

The application uses `try` and `except` blocks to handle invalid inputs and prevent unexpected errors during program execution.

## 👨‍💻 Author

Developed as a Python Object-Oriented Programming practice project.

---

⭐ Thank you for checking out this project!
