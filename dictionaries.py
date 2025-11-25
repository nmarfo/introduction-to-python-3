# Dictionaries store data in KEY:VALUE pairs {}

students = {
    "name": "Leo",
    "age": 22,
    "major": "computer science"
}
print(students)

#Accessing items in a dictionary
print(students["name"])               #Access by Key
print(students.get("major"))      #Access by "get"

#Add new item
students["graduation"] = 2025
print(students)

#Changing values
students["age"] = 23
print(students)

# Remove item
students.pop("major")
print(students)

# Check if KEY exists
if "height" in students:
    print("Key 'name' is the dictonary")

# Nested Dictionary
students = {
    "student1":{"name":"leo","age":20,}
    "student2":{"name":"nana","age":89,}
}

print(students["student1"][name]) # Nest