class Student:
    def __init__(self):
        self.name = input("Enter student name: ")

    def greet(self):
        print("Non-parameterized constructor executed.")
        print(f"Welcome, {self.name}!")


learner = Student()
learner.greet()
