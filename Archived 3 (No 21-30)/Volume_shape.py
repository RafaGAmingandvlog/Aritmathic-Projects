# Volume Shape
import time

print("===========")
print("Volume Object")
print("===========")

while True:
    print("1. Cube Volume")
    print("2. Rectangle Volume")
    print("3. Tube volume")
    print("4. Exit")
    choice = int(input("Enter your choice (1-4): "))

    if choice == 1:
        try:
            print("===========")
            print("Cube Volume")
            print("===========")
            side = float(input("Enter side length: "))
            volume = side * side * side
            print("===========")
            print(f"Cube Volume: {volume:.2f} Cm^3")
            print("===========")
            time.sleep(2)
        except ValueError:
            print("Invalid input")
            time.sleep(2)

    elif choice == 2:
        try:
            print("=============")
            print("Rectangle Volume")
            print("=============")
            height = float(input("Enter height: "))
            width = float(input("Enter width: "))
            length = float(input("Enter length: "))
            volume = height * width * length
            print("===========")
            print(f"Rectangle Volume: {volume:.2f} Cm^3")
            print("===========")
            time.sleep(2)
        except ValueError:
            print("Invalid input")
            time.sleep(2)

    elif choice == 3:
        try:
            print("===========")
            print("Tube Volume")
            print("===========")
            radius = float(input("Enter radius: "))
            height = float(input("Enter height: "))
            volume = 3.14 * radius * radius * height
            print("===========")
            print(f"Tube Volume: {volume:.2f} Cm^3")
            print("===========")
            time.sleep(2)
        except ValueError:
            print("Invalid input")
            time.sleep(2)
    
    elif choice == 4:
        print("Goodbye!")
        break
    
    else:
        print("Invalid input. Please try again.")
        time.sleep(2)