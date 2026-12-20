# Multilevel Inheritance in Python

**Name:** thilack.R  
**Reg no:** 26003316

## Aim
To write a Python program demonstrating multilevel inheritance across three classes to store and print a person's name, age, and city.

## Algorithm
1. Create `NameInfo` to store `name` with `get_name()`.
2. Create `AgeInfo(NameInfo)` extending `NameInfo` with `age` and `get_age()`.
3. Create `Resident(AgeInfo)` extending `AgeInfo` with `city` and `get_city()`.
4. Read name, age, and city from the user, instantiate `Resident`, and display all values.

## Program
```python
class NameInfo:
    def __init__(self, name):
        self.name = name

    def get_name(self):
        return self.name


class AgeInfo(NameInfo):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

    def get_age(self):
        return self.age


class Resident(AgeInfo):
    def __init__(self, name, age, city):
        super().__init__(name, age)
        self.city = city

    def get_city(self):
        return self.city


user_name = input("Enter name: ")
user_age = int(input("Enter age: "))
user_city = input("Enter city: ")

resident = Resident(user_name, user_age, user_city)
print("Name:", resident.get_name())
print("Age:", resident.get_age())
print("City:", resident.get_city())
```

## Output
```text
Enter name: Arjun
Enter age: 19
Enter city: Coimbatore
Name: Arjun
Age: 19
City: Coimbatore
```

## Result
The program demonstrates multilevel inheritance across `NameInfo`, `AgeInfo`, and `Resident`.
