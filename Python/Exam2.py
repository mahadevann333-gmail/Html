try :
    multipilication_number = float(input("Enter a number :"))

    if  multipilication_number == 0 :
        raise ZeroDivisionError("Any number multiplied by zero always equals zero.")
    
    else:
        for i in range(1,11):
            result = i * multipilication_number
            print(multipilication_number, " x ", i, " = ", round(result,2))

except ZeroDivisionError as zeroerror:
    print("Error : ",zeroerror)

except ValueError as negativeerror :
    print("Error : ",negativeerror )