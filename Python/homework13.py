school = int(input("how many student names they want to add"))

try:
    with open("students.txt", "r") as file:
        print("Existing student names:")
        print(file.read())

except FileNotFoundError:
    print("No existing student file found.")


with open("students.txt", "a") as file:
    for i in range(n):
        name = input("Enter student name: ")
        file.write(name + "\n")

print("\nUpdated list of student names:")
