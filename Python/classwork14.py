import random
import math

names = input("Enter guest names separated by commas:")

# Convert input into a list
name_list = names.split(",")

# Remove extra spaces
name_list = [name.strip() for name in name_list]

# Remove duplicate names
unique_names = list(set(name_list))

# Randomly select one name
selected_name = random.choice(unique_names)

# Reverse the selected name
reversed_name = selected_name[::-1]

# Count unique names
total_names = len(unique_names)

# Calculate rounded square root
sqrt_value = round(math.sqrt(total_names))

# Display results
print("Unique Names:", unique_names)
print("Selected Name:", selected_name)
print("Reversed Name:", reversed_name)
print("Total Unique Names:", total_names)
print("Rounded Square Root:", sqrt_value)
