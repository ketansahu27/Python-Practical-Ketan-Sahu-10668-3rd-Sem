"""
Name: Ketan Sahu
Roll Number: 10668-3rd-Sem
Unit: 2
Question Number: 2.2
Title: Functional Data Pipeline & Recursive Toolkit
"""

operation_count = 0  # Global scope: counts utility operations

def track_operation():
    global operation_count
    operation_count += 1

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    return 1 if n <= 1 else n * factorial(n - 1)

def recursive_sum(values):
    return 0 if not values else values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    middle = (low + high) // 2
    if values[middle] == target:
        return middle
    if target < values[middle]:
        return recursive_binary_search(values, target, low, middle - 1)
    return recursive_binary_search(values, target, middle + 1, high)

def greet(message="Welcome", name="Student"):
    track_operation()
    return f"{message}, {name}!"

def show_profile(**details):
    track_operation()
    return details

def transform_pipeline(numbers):
    clean = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    discounted = list(map(lambda x: round(x * 0.90, 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    return clean, evens, discounted, squared

def main():
    while True:
        print("\n--- FUNCTIONAL DATA PIPELINE ---")
        print("1. Fibonacci sequence")
        print("2. Factorial")
        print("3. Recursive list sum")
        print("4. Recursive binary search")
        print("5. Lambda / filter / map pipeline")
        print("6. Scope and argument demonstration")
        print("0. Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                n = int(input("How many Fibonacci terms? "))
                if not 0 <= n <= 30:
                    raise ValueError("Enter a value from 0 to 30.")
                track_operation()
                print([fibonacci(i) for i in range(n)])
            elif choice == "2":
                n = int(input("Enter a non-negative integer: "))
                track_operation()
                print("Factorial:", factorial(n))
            elif choice == "3":
                values = list(map(int, input("Enter integers separated by spaces: ").split()))
                track_operation()
                print("Recursive sum:", recursive_sum(values))
            elif choice == "4":
                values = sorted(map(int, input("Enter integers separated by spaces: ").split()))
                target = int(input("Target value: "))
                track_operation()
                print("Sorted list:", values)
                print("Index:", recursive_binary_search(values, target))
            elif choice == "5":
                values = list(map(float, input("Enter numbers separated by spaces: ").split()))
                clean, evens, discounted, squared = transform_pipeline(values)
                track_operation()
                print("Cleaned (non-negative):", clean)
                print("Even values:", evens)
                print("10% discounted:", discounted)
                print("Squared:", squared)
            elif choice == "6":
                name = input("Name: ").strip() or "Student"
                print(greet(name=name))
                print("Keyword details:", show_profile(course="Python", level="Beginner"))
                local_note = "This variable exists only inside main()."
                print("Local scope example:", local_note)
                print("Global operation count:", operation_count)
            elif choice == "0":
                print("Total operations executed:", operation_count)
                break
            else:
                print("Invalid choice.")
        except ValueError as error:
            print("Input error:", error)

if __name__ == "__main__":
    main()
