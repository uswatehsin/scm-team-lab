def add(a, b):
    return a + b
print("Add:", add(10, 5))

def multiply(a, b):
    return a * b
print("Multiply:", multiply(10, 5))

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b
print("Divide:", divide(10, 5))

