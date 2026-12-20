# Hierarchical Inheritance in Python

**Name:** thilack.R  
**Reg no:** 26003316

## Aim
To write a Python program demonstrating hierarchical inheritance where `Employee` and `Patient` both inherit from a common `Person` base class.

## Algorithm
1. Define the base class `Person` storing `name` and `age`.
2. Define `Employee(Person)` adding `emp_id` and `department`, with a `display()` method.
3. Define `Patient(Person)` adding `patient_id` and `condition`, with a `display()` method.
4. Accept user input for one employee and one patient, create both objects, and print their details.

## Program
```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Employee(Person):
    def __init__(self, name, age, emp_id, department):
        super().__init__(name, age)
        self.emp_id = emp_id
        self.department = department

    def display(self):
        print("\n--- Employee Details ---")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.emp_id)
        print("Department:", self.department)


class Patient(Person):
    def __init__(self, name, age, patient_id, condition):
        super().__init__(name, age)
        self.patient_id = patient_id
        self.condition = condition

    def display(self):
        print("\n--- Patient Details ---")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Patient ID:", self.patient_id)
        print("Condition:", self.condition)


e_name = input("Enter employee name: ")
e_age = int(input("Enter employee age: "))
e_id = input("Enter employee ID: ")
e_dept = input("Enter department: ")

p_name = input("Enter patient name: ")
p_age = int(input("Enter patient age: "))
p_id = input("Enter patient ID: ")
p_cond = input("Enter condition: ")

emp = Employee(e_name, e_age, e_id, e_dept)
pat = Patient(p_name, p_age, p_id, p_cond)

emp.display()
pat.display()
```

## Output
```text
Enter employee name: Karthik
Enter employee age: 28
Enter employee ID: EMP402
Enter department: Engineering
Enter patient name: Priya
Enter patient age: 22
Enter patient ID: PAT118
Enter condition: Cold

--- Employee Details ---
Name: Karthik
Age: 28
Employee ID: EMP402
Department: Engineering

--- Patient Details ---
Name: Priya
Age: 22
Patient ID: PAT118
Condition: Cold
```

## Result
The program demonstrates hierarchical inheritance with both `Employee` and `Patient` reusing attributes from `Person`.
