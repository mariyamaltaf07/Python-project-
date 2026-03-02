# ---------------------------------------
# Simple Command-Line Calculator
# ---------------------------------------

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero!"
    return a / b


def clear():
    return "Calculator cleared."


def calculate(choice, num1, num2):
    """
    This function performs calculation
    based on user choice.
    """
    if choice == "1":
        return add(num1, num2)
    elif choice == "2":
        return subtract(num1, num2)
    elif choice == "3":
        return multiply(num1, num2)
    elif choice == "4":
        return divide(num1, num2)
    else:
        return "Invalid operation!"


def display_menu():
    print("\n===== Simple Calculator =====")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Clear")
    print("6. Exit")


def main():
    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ")

        if choice == "6":
            print("Exiting calculator... Goodbye!")
            break

        elif choice == "5":
            print(clear())
            continue

        elif choice in ["1", "2", "3", "4"]:
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Error: Please enter valid numbers!")
                continue

            result = calculate(choice, num1, num2)
            print("Result:", result)

        else:
            print("Invalid choice! Please select between 1-6.")


# Run the program
if __name__ == "__main__":
    main()
