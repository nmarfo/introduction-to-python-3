# letters.py

# Create a list with 6 words
words = ["apple", "dog", "banana", "car", "orange", "book"]

# Counter for words with 5 or more letters
count = 0

# Use a for loop to go through each word
for word in words:
    if len(word) >= 5:
        count += 1

# Print the result
print("Number of words with 5 or more letters:", count)
