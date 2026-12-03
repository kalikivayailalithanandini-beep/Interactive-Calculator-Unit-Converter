def calculator():
    print("\n--- Basic Calculator ---")

    num1 = float(input("Enter first number: "))
    operator = input("Enter operator (+, -, *, /): ")
    num2 = float(input("Enter second number: "))

    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        if num2 != 0:
            result = num1 / num2
        else:
            print("Cannot divide by zero.")
            return
    else:
        print("Invalid operator.")
        return

    print("Result:", result)


def unit_converter():
    print("\n--- Unit Converter ---")
    print("1. Kilometers to Miles")
    print("2. Celsius to Fahrenheit")

    choice = input("Enter your choice: ")

    if choice == "1":
        km = float(input("Enter distance in kilometers: "))
        miles = km * 0.621371
        print("Distance in miles:", miles)

    elif choice == "2":
        celsius = float(input("Enter temperature in Celsius: "))
        fahrenheit = (celsius * 9 / 5) + 32
        print("Temperature in Fahrenheit:", fahrenheit)

    else:
        print("Invalid choice.")

def main():
    while True:
        print("\n==============================")
        print(" Interactive Calculator")
        print(" & Unit Converter")
        print("==============================")
        print("1. Basic Calculator")
        print("2. Unit Converter")
        print("3. Exit")

choice = input("Enter your choice: ")

while choice not in ["1", "2", "3"]:
    print("Invalid choice. Please try again.")
    choice = input("Enter your choice: ")

if choice == "1":
    calculator()

elif choice == "2":
    unit_converter()

elif choice == "3":
    print("Thank you for using the program!")