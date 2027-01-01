import art


# -------------------- Mathematical Functions --------------------

def add(n1, n2):
    return n1 + n2


def subtract(n1, n2):
    return n1 - n2


def multiply(n1, n2):
    return n1 * n2


def divide(n1, n2):
    return n1 / n2


# -------------------- Operations Dictionary --------------------

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


# -------------------- Calculator --------------------

def calculator():
    print(art.logo)
    first_number = float(input("Enter the first number: "))
    should_continue = True

    while should_continue:
        print("\nAvailable operators:")

        for operator in operations:
            print(operator)

        selected_operator = input("\nSelect an operator: ").strip()
        second_number = float(input("Enter the second number: "))

        # Retrieve and call the selected mathematical function.
        result = operations[selected_operator](first_number, second_number)

        print("\n" + "-" * 35)
        print(f"{first_number} {selected_operator} {second_number} = {result}")
        print("-" * 35)

        go_again = input(
            f"\nContinue calculating with {result}? (Y/N): "
        ).strip().lower()

        if go_again == "y":
            first_number = result
        else:
            should_continue = False


# -------------------- Start and Restart --------------------

if __name__ == "__main__":
    while True:
        calculator()
        print("\n" * 20)
