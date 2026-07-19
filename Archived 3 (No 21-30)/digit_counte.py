# Digit Counter
import time

print("===========")
print("Digit Counter")
print("===========")

try:
    number = int(input("Enter a number: "))
    digits = len(str(number))
    print("===========")
    print(f"Number of digits: {digits}")
    print("===========")
    time.sleep(2)
except ValueError:
    print("Invalid input")
    time.sleep(2)