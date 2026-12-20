# Destructor in Python

**Name:** thilack.R  
**Reg no:** 26003316

## Aim
To write a Python program demonstrating how a constructor (`__init__`) and destructor (`__del__`) execute during an object's lifecycle.

## Algorithm
1. Define a class `Session` with an `__init__` method that sets `self.state = 'Active'` and prints a message.
2. Define a `__del__` method that prints a cleanup message when the object is deleted.
3. Create an instance of `Session` and delete it using `del`.

## Program
```python
class Session:
    def __init__(self):
        self.state = "Active"
        print(f"Session initialized: {self.state}")

    def __del__(self):
        print("Session object destroyed.")


current = Session()
del current
```

## Output
```text
Session initialized: Active
Session object destroyed.
```

## Result
The program prints the initialization message on creation and the destruction message when `del` removes the object.
