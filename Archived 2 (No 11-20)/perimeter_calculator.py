# Perimeter Calculator
import time

print("====================")
print("Perimeter Calculator")
print("====================")

while True:
    print("1. Rectangle Perimeter")
    print("2. Cube Perimeter")
    print("3. Exit")
    choice = int(input("Enter your choice (1-3): "))

    if choice == 1:
        print("===========")
        print("Rectangle Perimeter")
        print("===========")
        try:
            height = float(input("enter height: "))
            width = float(input("enter width: "))
            perimeter = 2 * (height + width)
            print("===========")
            print(f"Rectangle Perimeter: {perimeter:.2f} Cm")
            print("===========")
            time.sleep(2)
        except ValueError:
            print("Invalid input")
            time.sleep(2)

    elif choice == 2:
        print("===========")
        print("Cube Perimeter")
        print("===========")
        try:
            side = float(input("Enter side length: "))
            perimeter = 4 * side
            print("===========")
            print(f"Cube Perimeter: {perimeter:.2f} Cm")
            print("===========")
            time.sleep(2)
        except ValueError:
            print("Invalid input")
            time.sleep(2)

    elif choice == 3:
        print("Goodbye!")
        break

    else:
        print("Invalid input. Please try again.")
        time.sleep(2)