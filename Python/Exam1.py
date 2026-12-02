try :
    Row_count = int(input("Enter Row count :"))

    if  Row_count == 0 :
        raise ValueError("Number must be greater than zero.")
    
    elif Row_count < 0 :
        raise ValueError("Negative numbers are not allowed.")
    
    else:
        for i in range(1,Row_count+1):
            print("*" * i)

except ValueError as zeroerror:
    print("Error : ",zeroerror)
    
except ValueError as negativeerror :
    print("Error : ",negativeerror )