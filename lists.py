# lists are used to store MULTIPLE items in a single variab
my_list = [10, 20, 30, 40, 50]
print(my_list)

mixed_list = [1, "apple", 3.5, True]
print(mixed_list)

## Accessing list items by their names
fruits = ["apple", "banana", "cherry"]
print(fruits[0])
print(fruits[2])

#You can also use NEGATIVE indexes to count from the end
print(fruits[-2])

#MODIFY the list
fruits[1]= "mango"
print(fruits)

#Adding to list
fruits.append("orange") # Adds to end of the list
print(fruits)

fruits.insert(1, "kiwi")
print(fruits)

#Removing items
fruits.remove("apple")
print(fruits)

fruits.pop()
print(fruits) # removes from the end of the list

#check if item exists
if "mango" in fruits:
    print("Yes, mango is in the list!")

# List length
print(len(fruits))
print(fruits)