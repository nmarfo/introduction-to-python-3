print("Hello World from python!")
print(2)
print(2+3)
print(True)

#This is a single line comment
""""This is multiline comment.
If this executes, there is a problem somewhere."""

#create a variable
name = "Nana"
age = 77
middle_name = "Asiedu"
last_name = "Marfo"
found = False
print(name)

#concatenation
print("My name is: " + name + ", an i am " + str(age) + " years old." + middle_name)
print("Did he show up to class? " + str(found))

#format
#f""   f"""
print(f"My name is: {name}, and i am {age} years old.")
print(f"""  
Asiedu
      lalala
    middle{middle_name}
                printing

""")

# type() function helps us to know what type of data a variable is
print(type(name))
print(type(age))
print(type(found))

# casting
# helps us convert to different data types
print(20+int("20"))
print(20+age)

# input method
# is going to allow us to interact with the terminal and pass some variables
# print(input("Enter your name here: "))
# print(type(input("Enter your name here: ")))

# new_age = input("Enter your age here: ")
# print(new_age + age)
# print(str(age) + new_age)

x = int(input("enter first value: "))
y = int(input("enter second value: "))
print(x*y)