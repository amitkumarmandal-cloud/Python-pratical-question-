# Name: Amit Kumar Mandal
# ERP/Roll No: 10169
# Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student{i:02d}" for i in range(1, 21)],
    "Python": [78, 85, 66, 92, 74, 58, 81, 69, 88, 73, 95, 62, 77, 84, 55, 90, 71, 80, 67, 86],
    "Math":   [82, 79, 70, 94, 68, 61, 85, 72, 91, 76, 89, 64, 80, 87, 59, 93, 74, 83, 69, 88],
    "DBMS":   [75, 88, 63, 90, 72, 55, 79, 68, 85, 70, 92, 60, 76, 82, 52, 89, 73, 81, 65, 84],
    "Java":   [80, 83, 71, 96, 69, 57, 84, 74, 89, 77, 94, 66, 78, 86, 58, 91, 72, 82, 68, 87],
    "English":[86, 81, 75, 88, 79, 64, 83, 70, 90, 78, 92, 68, 82, 85, 61, 89, 76, 84, 72, 87]
}
df = pd.DataFrame(data)

subjects = ["Python", "Math", "DBMS", "Java", "English"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def get_grade(value):
    if value >= 80:
        return "A"
    if value >= 70:
        return "B"
    if value >= 60:
        return "C"
    if value >= 40:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(get_grade)
averages = df[subjects].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)

print("Subject averages:\n", averages.round(2))
print("\nStudent results:\n", df[["Name", "Total", "Percentage", "Grade"]].to_string(index=False))
print("\nGrade distribution:\n", grade_counts)

# 1. Bar chart: average marks in each subject.
plt.figure(figsize=(8, 5))
bars = plt.bar(averages.index, averages.values, label="Average marks")
plt.title("Average Marks by Subject")
plt.xlabel("Subject")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
for bar in bars:
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
             f"{bar.get_height():.1f}", ha="center")
plt.tight_layout()
plt.savefig("subject_average_bar.png", dpi=300)
plt.close()

# 2. Pie chart: percentage grade distribution; explode the largest slice.
plt.figure(figsize=(7, 6))
explode = [0.1 if count == grade_counts.max() and count > 0 else 0
           for count in grade_counts]
plt.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
        explode=explode, startangle=90)
plt.title("Student Grade Distribution")
plt.legend(grade_counts.index, title="Grades")
plt.tight_layout()
plt.savefig("grade_distribution_pie.png", dpi=300)
plt.close()

# 3. Histogram: overall percentages.
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=6, edgecolor="black", label="Students")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

df.to_csv("student_performance.csv", index=False)
print("\nSaved three high-DPI PNG charts and student_performance.csv")
