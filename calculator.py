
# Interactive Calculator and Unit Converter

# Conversion factors stored in one place
CONVERSIONS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}


# Function to safely read numbers
def read_number(prompt):
    while True:
        try:
            value = input(prompt).strip()

            if value == "":
                print("Input cannot be empty. Please try again.")
                continue

            return float(value)

        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Arithmetic functions
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero!"
    return a / b


# Unit conversion functions
def km_to_miles(km):
    return km * CONVERSIONS["km_to_miles"]


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def kg_to_pounds(kg):
    return kg * CONVERSIONS["kg_to_pounds"]


# Unit conversion menu
def unit_converter():
    while True:
        print("\n----- UNIT CONVERTER -----")
        print("1. Kilometers to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Kilograms to Pounds")
        print("4. Back to Main Menu")

        choice = input("Choose conversion: ").strip()

        if choice == "1":
            km = read_number("Enter kilometers: ")
            print("Miles:", round(km_to_miles(km), 2))

        elif choice == "2":
            celsius = read_number("Enter Celsius: ")
            print("Fahrenheit:", round(celsius_to_fahrenheit(celsius), 2))

        elif choice == "3":
            kg = read_number("Enter kilograms: ")
            print("Pounds:", round(kg_to_pounds(kg), 2))

        elif choice == "4":
            break

        else:
            print("Invalid choice! Select between 1 and 4.")


# Main calculator menu
def main():
    print("================================")
    print("  INTERACTIVE CALCULATOR")
    print("================================")

    while True:
        print("\n----------- MAIN MENU -----------")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Unit Converter")
        print("6. Quit")
        print("---------------------------------")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "6":
            print("Thank you for using the calculator!")
            print("Goodbye!")
            break

        elif choice == "5":
            unit_converter()

        elif choice in ("1", "2", "3", "4"):
            num1 = read_number("Enter first number: ")
            num2 = read_number("Enter second number: ")

            if choice == "1":
                result = add(num1, num2)

            elif choice == "2":
                result = subtract(num1, num2)

            elif choice == "3":
                result = multiply(num1, num2)

            else:
                result = divide(num1, num2)

            print("Result:", result)

        else:
            print("Invalid choice! Please select from 1 to 6.")


# Program execution starts here
if __name__ == "__main__":
    main()
