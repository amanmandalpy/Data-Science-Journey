# Day 3 - Student Performance Analyzer

print("===== STUDENT PERFORMANCE ANALYZER =====")

# Taking Student Information
name = input("Enter student name: ").strip().title()
age = int(input("Enter student age: "))
city = input("Enter student city: ").strip().upper()

# Taking Marks
maths = float(input("Enter Maths marks: "))
science = float(input("Enter Science marks: "))
english = float(input("Enter English marks: "))

# Calculations
total = maths + science + english
average = total / 3
percentage = (total / 300) * 100
highest_marks = max(maths, science, english)

# Display Information
print("\n===== RESULT =====")
print("Student Name:", name)
print("Student Age:", age)
print("Student City:", city)
print("Maths:", maths)
print("Science:", science)
print("English:", english)
print("Total Marks:", total)
print("Average:", round(average, 2))
print("Percentage:", round(percentage, 2))
print("Highest Marks:", highest_marks)

# Boolean Result
passed = maths >= 35 and science >= 35 and english >= 35
print("Passed:", passed)
