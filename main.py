import math_tools


def main():
    print("=== Simple Calculator ===")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Choose an operation (1-4): ")

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == "1":
            result = math_tools.add(num1, num2)

        elif choice == "2":
            result = math_tools.subtract(num1, num2)

        elif choice == "3":
            result = math_tools.multiply(num1, num2)

        elif choice == "4":
            result = math_tools.divide(num1, num2)

        else:
            print("Invalid choice.")
            return

        print(f"Result: {result}")

    except ValueError:
        print("Please enter valid numbers.")


if __name__ == "__main__":
    main()