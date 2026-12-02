
import random
import math

# Get customer names
names = input("Enter customer names separated by commas: ")

# Convert input into a list
name_list = names.split(",")

# Remove extra spaces
name_list = [name.strip() for name in name_list]

# Remove duplicate names
unique_names = list(set(name_list))

# Shuffle the names randomly
random.shuffle(unique_names)

# Pick 2 winners
winners = random.sample(unique_names, 2)

# Display winners with reversed names
print("\nLucky Draw Winners:")

for winner in winners:
    reversed_name = winner[::-1]
    print("Winner:", reversed_name)

# Count unique participants
total_participants = len(unique_names)

# Calculate rounded square root
sqrt_value = round(math.sqrt(total_participants))

# Display results
print("Total Unique Participants:", total_participants)
print("Rounded Square Root:", sqrt_value)
