"""
Name: Ketan Sahu
Roll Number: 10668-3rd-Sem
Unit: 2
Question Number: 2.3
Title: Fault-Tolerant Scientific Calculator & Logger
"""

import math

class NegativeSqrtError(Exception):
    """Raised when a real square root of a negative number is requested."""

history = []

def calculate(operation, a, b=None):
    if operation == "add":
        return a + b
    if operation == "subtract":
        return a - b
    if operation == "multiply":
        return a * b
    if operation == "divide":
        return a / b
    if operation == "power":
        return a ** b
    if operation == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot calculate real square root of a negative number.")
        return math.sqrt(a)
    if operation == "log":
        if a <= 0:
            raise ValueError("Logarithm input must be positive.")
        return math.log(a)
    if operation == "sin":
        return math.sin(math.radians(a))
    if operation == "cos":
        return math.cos(math.radians(a))
    if operation == "tan":
        return math.tan(math.radians(a))
    raise ValueError("Unknown operation.")

def main():
    operations = ["add", "subtract", "multiply", "divide", "power",
                  "sqrt", "log", "sin", "cos", "tan"]
    while True:
        print("\nOperations:", ", ".join(operations))
        print("Type 'history' to view valid calculations or 'exit' to quit.")
        operation = input("Operation: ").strip().lower()
        if operation == "exit":
            break
        if operation == "history":
            print(history or "No valid calculations yet.")
            continue

        try:
            if operation not in operations:
                raise ValueError("Choose an operation from the displayed list.")
            a = float(input("First number: "))
            b = None
            if operation in {"add", "subtract", "multiply", "divide", "power"}:
                b = float(input("Second number: "))
            result = calculate(operation, a, b)
            if isinstance(result, complex) or not math.isfinite(result):
                raise OverflowError("Result is not a finite real number.")
        except ZeroDivisionError:
            print("Error: Division by zero is not allowed.")
        except NegativeSqrtError as error:
            print("Custom error:", error)
        except OverflowError as error:
            print("Overflow error:", error)
        except ValueError as error:
            print("Input error:", error)
        else:
            record = {"operation": operation, "a": a, "b": b, "result": result}
            history.append(record)
            print("Result:", result)
        finally:
            print("Audit status: calculation attempt completed.")

    print("\nValid calculation history:")
    for item in history:
        print(item)

if __name__ == "__main__":
    main()
