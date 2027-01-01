print ("Homework 1") 

length = float (input("Length : ") )
width = float (input("Width : ") )

area = length * width
perimeter = 2 * (length + width)

print ("Area =" , area)
print ("perimeter =" , perimeter)


print("Homework 2") 
age = int(input("Age in years: "))

months = age * 12
days = age * 365

print("Months =", months)
print ("Days =", days)

print("Homework 3") 

usd = float(input("Amount in USD: "))
rate = float(input("IQD for 1 USD: "))

iqd = usd * rate

print(f"Amount in IQD = {iqd:,.0f}")

print("Homework 4") 
number = int(input("Enter an integer: "))

last = abs(number) % 10
rest = abs(number) // 10
if number < 0:
    rest = -rest

print("Last digit =", last)
print("Number without it =", rest)

print("Homework 5")
total = int(input("Minutes: "))

hours = total // 60
minutes = total % 60

print(f"{hours} h {minutes} min")
