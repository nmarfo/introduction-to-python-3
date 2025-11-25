# Create a tuple with at least 5 travel items
travel_bag = ("socks", "shirts", "towels", "toothbrush", "charger")

# Print the second and fourth items 
print("Second item:", travel_bag[1])
print("Fourth item:", travel_bag[3])

# Check if "shoes" is in the tuple
if "shoes" in travel_bag:
    print("You are ready to walk!")
else:
    print("You forgot your shoes!!")


# Essentials
essentials = ("passport", "wallet", "phone")

# Combine both into one final bag
final_bag = travel_bag + essentials

# Print the last item
print("Last item in your final bag:", final_bag[-1])
