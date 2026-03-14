salary = float(input("Your Salary: "))
kredit = float(input("The Loan To Be Taken Out: "))
employement = float(input("Employement Duration: "))

if (salary >= 3000):
    if(kredit >= 650):
        if (employement >= 2):
            print("The Loan Is Approved ")
        else:
            print("The Loan Receives Conditional Approval")
    elif(kredit < 650):
        print("The Loan Receives Conditional Approval")
    else:
        print("The Loan Is Rejected")
elif(salary < 3000):
    print("The Loan Receives Conditional Approval")
else:
    print("Invalid")
