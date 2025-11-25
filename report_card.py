# Create the dictionary
report_card = {
    "name": "Alice",
    "subject": "Math",
    "grades": (90, 85, 88)
}

# Print student's name and subject
print("Student Name:", report_card["name"])
print("Subject:", report_card["subject"])

# Calculate the average of the grades
average = sum(report_card["grades"]) / len(report_card["grades"])

# Add a new key called "average"
report_card["average"] = average

# Print performance message based on average
if average >= 90:
    print("excellent")
elif 70 <= average <= 89:
    print("good job")
else:
    print("needs improvement!")

# Remove the "subject" key
report_card.pop("subject")

# Print the updated dictionary
print("Updated report card:", report_card)
