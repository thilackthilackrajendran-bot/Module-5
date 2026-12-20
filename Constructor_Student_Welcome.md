# Default Constructor: Student Welcome Message

**Name:** thilack.R  
**Reg no:** 26003316

## Aim
To write a Python program demonstrating a non-parameterized constructor (`__init__`) that reads a student's name and prints a welcome message.

## Algorithm
1. Define a `Student` class with a default constructor `__init__(self)`.
2. Read the student's name inside `__init__` and assign it to `self.name`.
3. Add a `greet(self)` method to display a welcome message.
4. Create a `Student` object and invoke `greet()`.

## Program
```python
class Student:
    def __init__(self):
        self.name = input("Enter student name: ")

    def greet(self):
        print("Non-parameterized constructor executed.")
        print(f"Welcome, {self.name}!")


learner = Student()
learner.greet()
```

## Output
```text
Enter student name: Thilack
Non-parameterized constructor executed.
Welcome, Thilack!
```

## Result
The program initializes the `Student` object with a default constructor and displays the welcome message.
