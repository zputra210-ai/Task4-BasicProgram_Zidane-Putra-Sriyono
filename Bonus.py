salary = float(input("Your Salary: "))
year = float(input("Year's Service: "))

dis1 = 25/100
dis2 = 15/100
dis3 = 5/100

bonus1 = salary * dis1
bonus2 = salary * dis2
bonus3 = salary * dis3

if (year >= 10):
    total = salary + bonus1
elif (year >= 5):
    total = salary + bonus2
elif (year > 1):
    total = salary + bonus3
else:
    total = salary

print(f"{'Your Salary: '} ${total:,}{'Dollar'}")

