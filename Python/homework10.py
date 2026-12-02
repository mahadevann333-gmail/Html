
from abc import ABC, abstractmethod

# Abstract User class
class User(ABC):

    def __init__(self, name, account_year):
        self.name = name
        self.account_year = account_year

    # Calculate account age
    def account_age(self):
        return 2025 - self.account_year

    # Abstract method
    @abstractmethod
    def get_role(self):
        pass


# Admin subclass
class Admin(User):

    def get_role(self):
        return "Admin"

    def __str__(self):
        return "Name: {}, Role: {}, Account Age: {} years".format(
            self.name, self.get_role(), self.account_age()
        )


# Guest subclass
class Guest(User):

    def get_role(self):
        return "Guest"

    def __str__(self):
        return "Name: {}, Role: {}, Account Age: {} years".format(
            self.name, self.get_role(), self.account_age()
        )


# Create objects
admin1 = Admin("Rahul", 2020)
guest1 = Guest("Arun", 2023)

# Print roles
print("Admin Role:", admin1.get_role())
print("Guest Role:", guest1.get_role())

# Print account age
print("Admin Account Age:", admin1.account_age(), "years")
print("Guest Account Age:", guest1.account_age(), "years")

# Print object messages
print(admin1)
print(guest1)
