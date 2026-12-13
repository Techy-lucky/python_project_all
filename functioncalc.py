def calculate(a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        return a / b if b != 0 else "Cannot divide by zero"
    else:
        return "Unknown operator"

print(calculate(10, 5, "+"))
print(calculate(10, 5, "/"))
print(calculate(10, 0, "/"))