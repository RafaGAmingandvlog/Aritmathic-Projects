# Operation aritmathic
import time

while True:
    print("Operation aritmathic")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Exit")
    form = input("Enter your choice: ")

    if form == "1":
        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print(f"Answer: {a + b:.2f}")
            time.sleep(2)
        except ValueError:
            print("Invalid input")
            time.sleep(2)

    elif form == "2":
        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print(f"Answer: {a - b:.2f}")
            time.sleep(2)
        except ValueError:
            print("Invalid input")
            time.sleep(2)

    elif form == "3":
        break

    else:
        print("Invalid input")
        time.sleep(2)

