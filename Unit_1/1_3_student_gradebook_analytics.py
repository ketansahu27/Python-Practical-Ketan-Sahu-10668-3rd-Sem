"""
Name: Ketan Sahu
Roll Number: 10668-3rd-Sem
Unit: 1
Question Number: 1.3
Title: Immutable Student Gradebook Analytics
"""

def get_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"

def main():
    students = []
    n = int(input("Enter number of students: "))
    if n <= 0:
        print("Number of students must be positive.")
        return

    for i in range(n):
        print(f"\nStudent {i + 1}")
        roll = input("Roll number: ").strip()
        name = input("Name: ").strip()
        marks = tuple(float(input(f"Marks in subject {j + 1} (out of 100): "))
                      for j in range(4))
        if any(mark < 0 or mark > 100 for mark in marks):
            print("Marks must be between 0 and 100. Please re-enter this student.")
            return
        students.append((roll, name, marks))

    gradebook = tuple(students)  # Nested tuple: immutable record structure
    results = []
    subject_totals = [0.0] * 4
    passed_all = 0

    print("\n" + "=" * 65)
    print(f"{'ROLL':<10}{'NAME':<18}{'TOTAL':>8}{'PERCENT':>11}{'GRADE':>9}")
    print("=" * 65)

    for roll, name, marks in gradebook:  # Tuple unpacking
        total = sum(marks)
        percentage = total / 4
        grade = get_grade(percentage)
        results.append((name, percentage, total, grade))
        for index, mark in enumerate(marks):
            subject_totals[index] += mark
        if all(mark >= 40 for mark in marks):
            passed_all += 1
        print(f"{roll:<10}{name:<18}{total:>8.1f}{percentage:>10.2f}%{grade:>9}")

    topper = max(results, key=lambda item: item[1])
    lowest = min(results, key=lambda item: item[1])
    print("\nClass topper:", topper[0], f"({topper[1]:.2f}%)")
    print("Lowest scorer:", lowest[0], f"({lowest[1]:.2f}%)")
    print("Subject-wise averages:",
          tuple(round(total / n, 2) for total in subject_totals))
    print("Students passing all subjects:", passed_all)
    ranked_names = tuple(item[0] for item in sorted(results, key=lambda item: item[1], reverse=True))
    print("Ranked tuple of names:", ranked_names)

if __name__ == "__main__":
    main()
