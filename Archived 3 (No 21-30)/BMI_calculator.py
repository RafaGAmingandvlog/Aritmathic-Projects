# BMI Calculator
import time

print("===============")
print("BMI Calculator")
print("===============")

while True:
    print("1. Calculate BMI")
    print("2. Exit")
    choice = int(input("Enter your choice (1-2): "))

    if choice == 1:
        try:
            print("===========")
            print("Calculate BMI")
            print("===========")
            weight = float(input("Enter weight in kilograms: "))
            height = float(input("Enter height in meters: "))
            bmi = weight / (height * height)
            print("===========")
            print(f"BMI: {bmi:.2f}")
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