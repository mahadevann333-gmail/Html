python = {"Aadhi" , "Sooraj" , "Vinu"} 
Datascience = {"Abhi" , "Amritha" , "Rahul"}

# Add New student
python.add("Josh")
print(python)

# Remove one student from  Data Science 
Datascience.remove("Abhi")
print(Datascience)

# Display the names of students
print(python & Datascience)

# Find students in  Python course
print(python - Datascience)

# Display the combined list of all students
print(python | Datascience)

# Create a dictionary
course = {"python" : len(python) ,
          "Datascience" : len(Datascience)
          }

# print loop
for x , y in course.items():
    print(x ,y)

# Using dictionary comprehension
squares = {x: y*2 for x , y in course.items() }
print(squares)