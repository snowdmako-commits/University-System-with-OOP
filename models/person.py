
class Person:

    def __init__(self, name, surname, age):
        self.name = name
        self.surname = surname
        self.age = age

    def __str__(self):
        return (
            f"\nName: {self.name}"
            f"\nSurname: {self.surname}"
            f"\nAge: {self.age}"
        )
