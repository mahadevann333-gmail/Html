class Calculator:

    def addition(self, a, b):
        print("Addition:", a + b)

    def subtraction(self, a, b):
        print("Subtraction:", a - b)

    def multiplication(self, a, b):
        print("Multiplication:", a * b)

    def division(self, a, b):
        if b != 0:
            print("Division:", a / b)
        else:
            print("Cannot divide by zero")


# Create object
obj = Calculator()

# Get input
num1 = float(input("Enter first number: "))
operator =input ("Enter operator(+,-,*,/):")
num2 = float(input("Enter second number: "))

# check operator
if operator =="+":
 obj.addition(num1, num2)

elif operator =="-":
 obj.subtraction(num1, num2)

elif operator =="*":
 obj.multiplication(num1, num2)

elif operator =="/":
 obj.division(num1, num2)

else:
    print("Invalid operator")