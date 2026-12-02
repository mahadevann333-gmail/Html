student_details = [{id:1 , "name":"Rajesh"},{id:2, "name":"Rahul"},{id:3 , "name":"Sruthi"}]

try :
    id_number = int(input("Enter a student id number  : "))

    if id_number > 0 and id_number < 4 :
        if id_number == 1 :
            print(" id :",student_details[0][id],"\n","Name :",student_details[0]["name"])
        elif id_number == 2 :
             print(" id :",student_details[1][id],"\n","Name :",student_details[1]["name"])
        else:
             print(" id :",student_details[2][id],"\n","Name :",student_details[2]["name"])

    else:
        raise ValueError("No student found with the given student ID.")

except ValueError as error :
    print("Error : ",error)