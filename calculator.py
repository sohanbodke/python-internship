

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def get_number(prompt):
    
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def main():
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }

    print("=" * 35)
    print("        PYTHON CLI CALCULATOR")
    print("=" * 35)

    while True:
        print("\nAvailable operations: +  -  *  /")
        print("Enter 'q' to quit.")

        choice = input("Choose an operation: ").strip().lower()

        if choice in ("q", "quit", "exit"):
            print("Thank you for using the calculator. Goodbye!")
            break

        if choice not in operations:
            print("Invalid operation. Please choose +, -, *, or /.")
            continue

        first_number = get_number("Enter the first number: ")
        second_number = get_number("Enter the second number: ")

        try:
            result = operations[choice](first_number, second_number)
            print(f"Result: {first_number:g} {choice} {second_number:g} = {result:g}")
        except ZeroDivisionError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
