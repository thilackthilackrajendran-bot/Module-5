class Adder:
    def add(self, a, b):
        return a + b


class Subtractor:
    def subtract(self, a, b):
        return a - b


class Calculator(Adder, Subtractor):
    def divide(self, a, b):
        if b == 0:
            return "Cannot divide by zero"
        return a / b


num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

calc = Calculator()
print("Addition:", calc.add(num1, num2))
print("Subtraction:", calc.subtract(num1, num2))
print("Division:", calc.divide(num1, num2))
