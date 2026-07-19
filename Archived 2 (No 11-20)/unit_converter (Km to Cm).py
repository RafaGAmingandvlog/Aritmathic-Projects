# Unit Converter (Km to CM)
import time

print("===============")
print("Unit Converter")
print("===============")

while True:
    print("1. Kilometer to Centimeter")
    print("2. Exit")
    choice = int(input("Enter your choice (1-2): "))

    if choice == 1:
        print("===========")
        print("Kilometer to Centimeter")
        print("===========")
        try:
            kilometer = float(input("Enter kilometer: "))
            centimeter = kilometer * 100000
            print("===========")
            print(f"Centimeter: {centimeter:.2f} Cm")
            print("===========")
            time.sleep(2)
        except ValueError:
            print("Invalid input")
            time.sleep(2)

    elif choice == 2:
        print("Goodbye!")
        break

    else:
        print("Invalid input. Please try again.")
        time.sleep(2)