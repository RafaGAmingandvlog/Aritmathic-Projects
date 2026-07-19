# average calculator
import time

print("=====================")
print("Average Calculator")
print("=====================")
time.sleep(2)

while True:
    print("1. Average 3 Numbers")
    print("2. Average 4 Numbers")
    print("3. Exit")
    choice = int(input("Enter your choice (1-3): "))

    if choice == 1:
        print("===========")
        print("Average 3 Numbers")
        print("===========")
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            num3 = float(input("Enter third number: "))
            average = (num1 + num2 + num3) / 3
            print("===========")
            print(f"Average: {average:.2f}")
            print("===========")
            time.sleep(2)
        except ValueError:
            print("Invalid input")
            time.sleep(2)

    elif choice == 2:
        print("===========")
        print("Average 4 Numbers")
        print("===========")
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            num3 = float(input("Enter third number: "))
            num4 = float(input("Enter fourth number: "))
            average = (num1 + num2 + num3 + num4) / 4
            print("===========")
            print(f"Average: {average:.2f}")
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