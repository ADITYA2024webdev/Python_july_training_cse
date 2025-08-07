class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "Error: Division by zero"
        return a / b

    def action(self, operation, a, b):
        if operation == "add":
            return self.add(a, b)
        elif operation == "subtract":
            return self.subtract(a, b)
        elif operation == "multiply":
            return self.multiply(a, b)
        elif operation == "divide":
            return self.divide(a, b)
        else:
            return "Invalid operation"

# Create an instance of Calculator
calc = Calculator()

# User input
action = input("Enter action (add, subtract, multiply, divide): ").lower()
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Call method
result = calc.action(action, a, b)

print("Result:", result)
