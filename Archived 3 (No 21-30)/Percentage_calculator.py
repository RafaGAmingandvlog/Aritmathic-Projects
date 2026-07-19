# Percentage Calculator
import time

print("=====================")
print("Percentage Calculator")
print("=====================")

while True:
    print("1. calculate discount")
    print("2. calculate rise")
    print("3. Exit")
    choice = int(input("Enter your choice (1-3): "))

    if choice == 1:
        print("===========")
        print("calculate discount")
        print("===========")
        try:
            price = float(input("Enter price: "))
            discount = float(input("Enter discount: "))
            discounted_price = price * (1 - discount / 100)
            print("===========")
            print(f"Discounted price: {discounted_price:.2f}")
            print("===========")
            time.sleep(2)
        except ValueError:
            print("Invalid input")
            time.sleep(2)

    elif choice == 2:
        print("===========")
        print("calculate rise")
        print("===========")
        try:
            price = float(input("Enter price: "))
            rise = float(input("Enter rise: "))
            increased_price = price * (1 + rise / 100)
            print("===========")
            print(f"Increased price: {increased_price:.2f}")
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