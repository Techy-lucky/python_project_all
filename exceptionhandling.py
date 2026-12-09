# 1. Basic try-except
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Error: Cannot divide by zero")


# 2. Multiple exceptions
try:
    num = int(input("Enter a number: "))
    print(10 / num)
except ValueError:
    print("Error: Please enter a valid integer")
except ZeroDivisionError:
    print("Error: Cannot divide by zero")


# 3. Catching the exception object
try:
    numbers = [1, 2, 3]
    print(numbers[5])
except IndexError as e:
    print(f"Error: {e}")


# 4. try-except-else-finally
try:
    file = open("data.txt", "r")
    content = file.read()
except FileNotFoundError:
    print("Error: File not found")
else:
    print("File read successfully")   # runs only if no exception
    file.close()
finally:
    print("This always runs")          # runs no matter what


# 5. Raising an exception manually
def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    return age

try:
    check_age(-5)
except ValueError as e:
    print(f"Error: {e}")


# 6. Custom exception
class InsufficientBalanceError(Exception):
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(f"Balance {balance} is less than withdrawal amount {amount}")

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError(balance, amount)
    return balance - amount

try:
    withdraw(1000, 1500)
except InsufficientBalanceError as e:
    print(f"Error: {e}")


# 7. Catching any exception (use sparingly)
try:
    x = int("abc")
except Exception as e:
    print(f"Something went wrong: {type(e).__name__} - {e}")