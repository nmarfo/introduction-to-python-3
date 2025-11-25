#Sets are UNORDERED, UNINDEXED, and have NO DUPLICATE

fruits = {"apple", "banana","cherry"}
print(fruits)

#NO DUPLICATES ALLOWED
fruits = {"apple", "banana","apple"}
print(fruits)

#check if item exist
print("banana" in fruits)

#Add item
fruits.add("orange")
print(fruits)

# Add multiple items
fruits.update(["kiwi", "mango"])
print(fruits)

# remove item
fruits.remove("banana")
print(fruits)

# If you're not sure an item exists, use discard() to avoid erros
fruits.discard("papaya")
print(fruits)

# Set operations (like math)
set1 = {1,2,3,4}
set2 = {3,4,5,6}

print(set1.union(set2))      # combine both with no duplicates
print(set1.intersection(set2))  #common elements (returns duplicates)
print(set1.difference(set2))  # Non duplicates in set1


