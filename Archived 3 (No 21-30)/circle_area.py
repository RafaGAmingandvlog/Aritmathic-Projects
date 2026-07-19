# Cicrle Area
import time

print("===========")
print("Circle Area")
print("===========")

try:
    radius = float(input("Enter radius: "))
    area = 3.14 * radius * radius
    print("===========")
    print(f"Circle Area: {area:.2f} Cm^2")
    print("===========")
    time.sleep(2)
except ValueError:
    print("Invalid input")
    time.sleep(2)