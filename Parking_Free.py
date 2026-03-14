kendaraan = input("Your Vihicle: ")
hour= float(input("Parking Duration: "))
kendaraan2 = kendaraan.capitalize()

motor1hour = 1
motornormal = 0.5
car1hour = 2
carnormal = 1
bus1hour = 3
busnormal = 2

if(kendaraan2 == "Motorcycle"):
    if(hour >1):
        hours = hour - 1
        parking = motor1hour + (hours * motornormal)
    elif(hour == 1):
        parking = motor1hour
    else:
        print("Invalid")
elif(kendaraan2 == "Car"):
    if(hour >1):
        hours = hour - 1
        parking = car1hour + (hours * carnormal)
    elif(hour == 1):
        parking = car1hour
    else:
        print("Invalid")
elif(kendaraan2 == "Bus"):
    if(hour > 1):
        hours = hour -1
        parking = bus1hour + (hours * busnormal)
    elif (hour == 1):
        parking = bus1hour
    else:
        print("Invalid")
else:
    print("Invalid")

print(f"{'Total Fee'} ${parking:.2f} {'Dollar'}" )
