legs1 = float(input("Right Legs: "))
legs2 = float(input("Left Legs: "))
base = float(input("Base: "))

if(legs1 == legs2 == base):
    print("Your Triangle is An Equilateral Triangle")
elif(legs1 == legs2 != base):
    print("Your Tirangle is An Isosceles Triangle")
elif(legs1 != legs2 != base):
    print("Your Triangle is A Scalene Triangle")
