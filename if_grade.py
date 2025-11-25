# if_grade.py

# Ask the user to enter a number from 1-100
score = int(input("Enter your score (1-100): "))

# Determine the grade
if score >= 90:
    print("Grade: A")
elif 80 <= score <= 89:
    print("Grade: B")
elif 70 <= score <= 79:
    print("Grade: C")
else:
    print("Grade: F")

# Check if the student passed
passed = score >= 70

# Print message based on pass/fail
if passed:
    print("congratulations!")
else:
    print("Try Again!!!")
