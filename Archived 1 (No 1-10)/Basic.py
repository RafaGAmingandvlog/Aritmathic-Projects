# Basic Aritmathic
import time

def addition():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        return num1 + num2
    except ValueError:
        print("Invalid input")
        return 0

def subtraction():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        return num1 - num2
    except ValueError:
        print("Invalid input")
        return 0

def multiply():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        return num1 * num2
    except ZeroDivisionError:
        print("Cannot divide by zero.")
        return 0

def divide():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        return num1 / num2
    except ValueError:
        print("Invalid input")
        return 0

def modulo():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        return num1 % num2
    except ValueError:
        print("Invalid input")
        return 0

def floor_division():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        return num1 // num2
    except ValueError:
        print("Invalid input")
        return 0

def exponent():
    try:
        num1 = float(input("Enter first number: "))
        exp = float(input("Enter exponent: "))
        return num1 ** exp
    except ValueError:
        print("Invalid input")
        return 0

def square_root():
    try:
        num1 = float(input("Enter number: "))
        return num1 ** (1/2)
    except ValueError:
        print("Invalid input")
        return 0

def absolute_value():
    try:
        num1 = float(input("Enter number: "))
        return abs(num1)
    except ValueError:
        print("Invalid input")
        return 0

def main():
    print("=======================")
    print("Welcome to Basic Aritmathic")
    print("=======================")
    print("Rules to use: ")
    print("1. Enter only numbers")
    print("2. decimals use '.' not ','")
    print("3. Enjoy")
    time.sleep(2)

    while True:
        print("=======================")
        print("A. Addition")
        print("B. Subtraction")
        print("C. Multiply")
        print("D. Divide")
        print("E. Modulo")
        print("F. Floor Division")
        print("G. Exponent")
        print("H. Square Root")
        print("I. Absolute Value")
        print("J. Exit")
        form = input("Enter your choice: ")

        if form == "A" or form == "a":
            print("===========")
            print("Addition")
            print(f"Answer: {addition():.2f}")
            time.sleep(2)

        elif form == "B" or form == "b":
            print("===========")
            print("Subtraction")
            print(f"Answer: {subtraction():.2f}")
            time.sleep(2)

        elif form == "C" or form == "c":
            print("===========")
            print("Multiply")
            print(f"Answer: {multiply():.2f}")
            time.sleep(2)

        elif form == "D" or form == "d":
            print("===========")
            print("Divide")
            print(f"Answer: {divide():.2f}")
            time.sleep(2)

        elif form == "E" or form == "e":
            print("===========")
            print("Modulo")
            print(f"Answer: {modulo():.2f}")
            time.sleep(2)

        elif form == "F" or form == "f":
            print("===========")
            print("Floor Division")
            print(f"Answer: {floor_division():.2f}")
            time.sleep(2)

        elif form == "G" or form == "g":
            print("===========")
            print("Exponent")
            print(f"Answer: {exponent():.2f}")
            time.sleep(2)

        elif form == "H" or form == "h":
            print("===========")
            print("Square Root")
            print(f"Answer: {square_root():.2f}")
            time.sleep(2)

        elif form == "I" or form == "i":
            print("===========")
            print("Absolute Value")
            print(f"Answer: {absolute_value():.2f}")
            time.sleep(2)

        elif form == "J" or form == "j":
            print("Goodbye")
            break

        else:
            print("Invalid input")
            time.sleep(2)


if __name__ == "__main__":
    main()