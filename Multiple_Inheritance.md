# Arithmetic Operations Using Multiple Inheritance

**Name:** thilack.R  
**Reg no:** 26003316

## Aim
To write a Python program demonstrating multiple inheritance to perform addition, subtraction, and division.

## Algorithm
1. Define `Adder` with an `add(self, a, b)` method.
2. Define `Subtractor` with a `subtract(self, a, b)` method.
3. Define `Calculator(Adder, Subtractor)` with a `divide(self, a, b)` method that guards against division by zero.
4. Read two floating-point numbers from the user and call all three methods on a `Calculator` object.

## Program
```python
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
```

## Output
```text
Enter first number: 36
Enter second number: 6
Addition: 42.0
Subtraction: 30.0
Division: 6.0
```

## Result
The `Calculator` class inherits methods from both `Adder` and `Subtractor` and performs addition, subtraction, and division.
