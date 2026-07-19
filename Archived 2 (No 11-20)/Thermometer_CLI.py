# Thermometer
import time

while True:
    def main():
        print("============")
        print("Thermometer")
        print("============")
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        print("3. Exit")

        form = input("Enter your choice: ")

        if form == "1":
            celsius = float(input("Enter temperature in Celsius: "))
            fahrenheit = celsius * 9/5 + 32
            print(f"{celsius} Celsius is equal to {fahrenheit} Fahrenheit.")
            time.sleep(2)

        elif form == "2":
            fahrenheit = float(input("Enter temperature in Fahrenheit: "))
            celsius = fahrenheit - 32 * 5/9
            print(f"{fahrenheit} Fahrenheit is equal to {celsius} Celsius.")
            time.sleep(2)

        elif form == "3":
            print("Goodbye!")
            break
            
        else:
            print("Invalid input. Please try again.")

    if __name__ == "__main__":
        main()