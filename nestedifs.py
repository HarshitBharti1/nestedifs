# take input for the student if he can sit in exam or not
medical_cause = input("did you have a medical cause Y or N: ")
# take attendance
atten = int(input("enter the attendance for student: "))

# checking the user predicting

if medical_cause == "Y": #check statement 1
    print("You are allowed")
else:
    if atten>=75: #check statement 2
        print("Allowed")
    else:
        print("You are not allowed")
