watt = float(input("Daily Watt Usage: "))

hour = float(input("Daily Usage Time: "))
kwh1 = (watt * hour) / 1000

dis1 = 0.10
dis2 = 0.15
dis3 = 0.20

if (kwh1 <= 100):
    kwhbill = kwh1 * dis1
elif(kwh1 < 300):
    kwhbill = kwh1 * dis2
elif (kwh1 >= 300):
    kwhbill = kwh1 * dis3
else:
    print("Invalid")

print("Your Kwh/Day: ", kwh1, "Kwh")
print(f"{'Total Bill:'} ${kwhbill:.2f}{'Dollar'}")