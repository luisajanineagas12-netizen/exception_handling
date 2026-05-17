def get_numbers():
    numbers = []
    for i in range(2):
        while True:
            try:
                num = float(input(f"Enter number {i + 1}: "))
                numbers.append(num)
                break
            except ValueError:
                print("Invalid input. Please enter a valid number.")
    return numbers


def calculate(operation):
    numbers = get_numbers()
    try:
        if operation == "1":
            return numbers[0] + numbers[1]
        elif operation == "2":
            return numbers[0] - numbers[1]
        elif operation == "3":
            return numbers[0] * numbers[1]
        elif operation == "4":
            return numbers[0] / numbers[1]
        else:
            print("Invalid operation choice.")
            return None
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
        return None


def main():
    print(
        "___________BASIC CALCULATOR___________"
        " \n  1. Addition (+)"
        " \n  2. Subtraction (-)"
        " \n  3. Multiplication (*)"
        " \n  4. Division (/)"
        "\n "
    )

    while True:
        operations = input("Choose an operation to use: ")
        result = calculate(operations)

        if result is not None:
            print("= ", result)

        repeat = input("Do you want to repeat the calculation? (y/n): ").lower()
        if repeat != "y":
            print("Thank you!")
            break

main()