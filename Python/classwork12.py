import re

try:
    # Get book details
    title = input("Enter book title: ")
    year = input("Enter publication year: ")

    # Validate book title
    if not re.fullmatch(r"[A-Za-z ]+", title):
        raise ValueError("Error: Book title must contain only alphabets and spaces.")

    # Validate publication year
    if not re.fullmatch(r"(19|20)\d{2}", year):
        raise ValueError("Error: Publication year must be a 4-digit number starting with 19 or 20.")

    print("\nBook Details")
    print("Book Title:", title)
    print("Publication Year:", year)

    print("Book details accepted successfully!")

except ValueError as e:
    print(e)


finally:
    print("Mini Library System - Program Ended.")