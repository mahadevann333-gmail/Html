class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_details(self):
        print("My name is {}. I am {} years old.".format(self.name, self.age))


class Employee(Person):
    def __init__(self, name, age, employee_id):
        super().__init__(name, age)
        self.employee_id = employee_id

    def show_details(self):
        print("Employee Name:", self.name)
        print("Employee Age:", self.age)
        print("Employee ID:", self.employee_id)


# Main program
obj1 = Employee("Rahul", 22, "EMP101")

obj1.show_details()