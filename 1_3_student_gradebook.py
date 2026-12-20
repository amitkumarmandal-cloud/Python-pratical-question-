# Name: Amit Kumar Mandal
# ERP/Roll No: 10169
# Unit: 1 | Question: 1.3
# Immutable Student Gradebook Analytics

def grade(percentage):
    if percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"

students = []
n = int(input("Enter number of students: "))

for i in range(n):
    print(f"\nStudent {i + 1}")
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {j + 1} (out of 100): "))
                  for j in range(4))
    students.append((roll, name, marks))

# Store all records as a nested tuple (immutable structure).
students = tuple(students)
results = []

print("\n--- STUDENT RESULT ---")
for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    letter = grade(percentage)
    results.append((name, percentage, total, letter))
    print(f"{roll:>8} | {name:<18} | Total: {total:6.1f} | "
          f"Percentage: {percentage:5.1f}% | Grade: {letter}")

if results:
    topper = max(results, key=lambda item: item[1])
    lowest = min(results, key=lambda item: item[1])
    averages = tuple(sum(record[2][j] for record in students) / n for j in range(4))
    passed_all = sum(all(mark >= 40 for mark in record[2]) for record in students)
    ranking = tuple(item[0] for item in sorted(results, key=lambda item: item[1], reverse=True))

    print("\nClass topper:", topper[0], f"({topper[1]:.1f}%)")
    print("Lowest scorer:", lowest[0], f"({lowest[1]:.1f}%)")
    print("Subject-wise averages:", tuple(round(x, 2) for x in averages))
    print("Students passing all subjects:", passed_all)
    print("Ranked tuple of names:", ranking)
else:
    print("No student records entered.")
