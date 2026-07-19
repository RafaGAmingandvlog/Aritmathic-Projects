# Time Converter
import time

print("===============")
print("Time Converter")
print("===============")

while True:
    print("1. Seconds to Minutes")
    print("2. Seconds to Hours")
    print("3. Exit")
    choice = int(input("Enter your choice (1-3): "))

    if choice == 1:
        print("===========")
        print("Seconds to Minutes")
        print("===========")
        try:
            seconds = float(input("Enter seconds: "))
            minutes = seconds / 60
            print("===========")
            print(f"Minutes: {minutes:.2f} Min")
            print("===========")
            time.sleep(2)
        except ValueError:
            print("Invalid input")
            time.sleep(2)

    elif choice == 2:
        print("===========")
        print("Seconds to Hours")
        print("===========")
        try:
            seconds = float(input("Enter seconds: "))
            hours = seconds / 3600
            print("===========")
            print(f"Hours: {hours:.2f} Hr")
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