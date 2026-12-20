# Name: Amit Kumar Mandal
# ERP/Roll No: 10169
# Unit: 2 | Question: 2.3
# Fault-Tolerant Scientific Calculator & Logger

import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""

history = []

def calculate(choice, value, second=None):
    if choice == "1":
        if second == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return value / second
    if choice == "2":
        return value ** second
    if choice == "3":
        if value < 0:
            raise NegativeSqrtError("Square root of a negative number is invalid.")
        return math.sqrt(value)
    if choice == "4":
        return math.log(value)
    if choice == "5":
        return math.sin(math.radians(value))
    if choice == "6":
        return math.cos(math.radians(value))
    if choice == "7":
        return math.tan(math.radians(value))
    raise ValueError("Invalid menu choice.")

while True:
    print("\n1.Divide  2.Power  3.Square root  4.Natural log")
    print("5.Sin  6.Cos  7.Tan  0.Exit")
    choice = input("Choose operation: ")
    if choice == "0":
        break

    try:
        a = float(input("Enter number: "))
        b = float(input("Enter second number: ")) if choice in ("1", "2") else None
        result = calculate(choice, a, b)
        if not math.isfinite(result):
            raise OverflowError("Result is too large or not finite.")
    except ValueError as error:
        print("Value error:", error)
    except ZeroDivisionError as error:
        print("Math error:", error)
    except NegativeSqrtError as error:
        print("Custom error:", error)
    except OverflowError as error:
        print("Overflow error:", error)
    else:
        print("Result:", result)
        history.append((choice, a, b, result))
    finally:
        print("Audit status: calculation attempt completed.")

print("\nValid calculation history:")
for item in history:
    print(item)
print("Total valid calculations:", len(history))
