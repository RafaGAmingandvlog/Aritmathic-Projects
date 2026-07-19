# Cirlce Perimeter
import time

print("===========")
print("Circle Perimeter")
print("===========")

try:
    radius = float(input("Enter radius: "))
    perimeter = 2 * 3.14 * radius
    print("===========")
    print(f"Circle Perimeter: {perimeter:.2f} Cm")
    print("===========")
    time.sleep(2)
except ValueError:
    print("Invalid input")
    time.sleep(2)