# Area Calculator
import time

print("===============")
print("Area Calculator")
print("===============")
time.sleep(2)

while True:
    print("1. Cube Area")
    print("2. Rectangle Area")
    print("3. Triangle Area")
    print("4. Exit")
    choice = int(input("Enter your choice (1-4): "))

    if choice == 1:
        print("===========")
        print("Cube Area")
        print("===========")
        try:
            side = float(input("Enter side length: "))
            area = side * side
            print("===========")
            print(f"Cube Area: {area:.2f} Cm^2")
            print("===========")
            time.sleep(2)
        except ValueError:
            print("Invalid input")
            time.sleep(2)

    elif choice == 2:
        print("=============")
        print("Rectangle Area")
        print("=============")
        try:
            height = float(input("Enter height: "))
            area = float(input("Enter width: "))
            area = height * area
            print("===========")
            print(f"Rectangle Area: {area:.2f} Cm^2")
            print("===========")
            time.sleep(2)
        except ValueError:
            print("Invalid input")
            time.sleep(2)

    elif choice == 3:
        print("===========")
        print("Triangle Area")
        print("===========")
        try:
            base = float(input("Enter base: "))
            height = float(input("Enter height: "))
            area = base * height / 2
            print("===========")
            print(f"Triangle Area: {area:.2f} Cm^2")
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
    