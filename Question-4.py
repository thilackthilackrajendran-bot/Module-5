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
