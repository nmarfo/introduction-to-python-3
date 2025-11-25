# party.py

# Create two sets
invited_friends = {"Alex", "Sam", "Leo", "Mina"}
rsvped = {"Mina", "Sam", "Jordan"}

# Print everyone who was invited (union)
print("Everyone invited:", invited_friends.union(rsvped))

# Print everyone who said they're going (rsvped)
print("RSVPed guests:", rsvped)

# Print those who haven't replied yet (difference)
print("Haven't replied yet:", invited_friends.difference(rsvped))

# Add two new names to invited_friends
invited_friends.add("Chris")
invited_friends.add("Taylor")

print("Updated invited friends:", invited_friends)

# One of the people canceled - remove them from rsvped
rsvped.remove("Jordan")
print("Updated RSVPed guests:", rsvped)

# Print how many total confirmed guests are attending
print("Total confirmed guests:", len(rsvped))

# Check if "Leo" is still coming
if "Leo" in rsvped:
    print("Leo is coming! ")
else:
    print("Leo is not coming ")
