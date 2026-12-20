"""
Name: Ketan Sahu
Roll Number: 10668-3rd-Sem
Unit: 5
Question Number: 5.2
Title: Multi-Chart Student Performance Report
"""

import pandas as pd
import matplotlib.pyplot as plt

def grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    return "F"

def main():
    data = {
        "Name": [f"Student_{i:02d}" for i in range(1, 26)],
        "Python": [88, 76, 92, 65, 81, 59, 95, 72, 84, 90, 63, 78, 86, 69, 91, 74, 82, 57, 96, 80, 68, 87, 73, 89, 77],
        "Maths":  [82, 71, 89, 61, 79, 64, 93, 75, 80, 88, 67, 83, 84, 70, 94, 72, 85, 60, 91, 78, 66, 90, 74, 86, 81],
        "DBMS":   [91, 80, 87, 70, 85, 62, 96, 77, 82, 92, 69, 81, 89, 73, 90, 76, 84, 58, 97, 83, 71, 88, 79, 93, 75],
        "OS":     [85, 74, 90, 66, 80, 57, 92, 71, 86, 89, 64, 79, 83, 68, 95, 73, 81, 55, 94, 82, 67, 91, 76, 88, 78],
        "English":[89, 82, 94, 72, 86, 68, 97, 79, 88, 91, 71, 85, 90, 75, 93, 80, 87, 65, 98, 84, 73, 92, 81, 95, 83],
    }
    df = pd.DataFrame(data)
    subjects = ["Python", "Maths", "DBMS", "OS", "English"]
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / len(subjects)
    df["Grade"] = df["Percentage"].apply(grade)

    print("STUDENT PERFORMANCE DATA")
    print(df.to_string(index=False))
    print("\nSubject averages:")
    print(df[subjects].mean().round(2))
    print("\nGrade distribution:")
    print(df["Grade"].value_counts().sort_index())

    # Chart 1: subject average bar chart
    averages = df[subjects].mean()
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(subjects, averages, label="Average marks")
    ax.set_title("Average Marks by Subject")
    ax.set_xlabel("Subject")
    ax.set_ylabel("Average Marks (out of 100)")
    ax.set_ylim(0, 110)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    for bar in bars:
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                f"{bar.get_height():.1f}", ha="center")
    fig.tight_layout()
    fig.savefig("subject_average_bar.png", dpi=300)
    plt.close(fig)

    # Chart 2: grade distribution pie chart with largest slice exploded
    grade_counts = df["Grade"].value_counts().sort_index()
    largest_index = grade_counts.values.argmax()
    explode = [0.12 if i == largest_index else 0 for i in range(len(grade_counts))]
    fig, ax = plt.subplots(figsize=(7, 6))
    ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
           startangle=90, explode=explode)
    ax.set_title("Student Grade Distribution")
    ax.legend(title="Grades", loc="best")
    fig.tight_layout()
    fig.savefig("grade_distribution_pie.png", dpi=300)
    plt.close(fig)

    # Chart 3: percentage histogram
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
    ax.set_title("Distribution of Overall Percentages")
    ax.set_xlabel("Overall Percentage")
    ax.set_ylabel("Number of Students")
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig("percentage_histogram.png", dpi=300)
    plt.close(fig)

    df.to_csv("student_performance.csv", index=False)
    print("\nSaved three high-resolution PNG charts and student_performance.csv")

if __name__ == "__main__":
    main()
