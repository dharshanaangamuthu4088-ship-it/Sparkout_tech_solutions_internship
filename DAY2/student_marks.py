print("Let's analyze students' progress from the marks scored!")
s = int(input("Enter the number of students: "))
k = int(input("Enter the number of subjects: "))
marks = [[float(input(f"Enter marks for student {j+1} in subject {i+1}: "))for i in range(k)]for j in range(s)]

def calculate_average(marks, precision=2):
    averages = []
    for stu_mark in marks:
        average = sum(stu_mark) / len(stu_mark)
        averages.append(round(average, precision))
    return averages


def calculate_highest(marks):
    highest_marks = []
    for stu_mark in marks:
        highest_marks.append(max(stu_mark))
    return highest_marks


def calculate_lowest(marks):
    lowest_marks = []
    for stu_mark in marks:
        lowest_marks.append(min(stu_mark))
    return lowest_marks


avg = calculate_average(marks)
high = calculate_highest(marks)
low = calculate_lowest(marks)

for i in range(s):
    print(f"\nStudent {i+1}:")
    print(f"Average Marks = {avg[i]:.2f}")
    print(f"Highest Marks = {high[i]:.2f}")
    print(f"Lowest Marks = {low[i]:.2f}")
    print(f"Sorted Marks = {sorted(marks[i])}")

    print("Subject-wise Marks:")
    for subject_no, mark in enumerate(marks[i], start=1):
        print(f"Subject {subject_no}: {mark}")

print("\nAverage with 3 decimal places:")
print(calculate_average(marks, precision=3))
