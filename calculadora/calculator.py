"""Simple calculator that performs basic arithmetic operations."""


def main():
    """Run the calculator menu and control the user interaction flow."""

    options = """
    Choose the operation to perform
        1: add
        2: subtract
        3: multiply
        4: divide
    """

    i = True
    while i:
        print(options)
        option_user = input("Write your option: ")
        if option_user == "":
            print("\n\n\n === Select Option Please ===")
        elif not validate_option(int(option_user)):
            print("\n\n\n === Option not Valid ===")
        else:
            print()
            num1 = int(input("First Number: "))
            num2 = int(input("Second Number: "))
            result = calculator(num1, num2, int(option_user))
            print(f"The result is: {convert_number(result)}")
            j = True
            while j:
                print("\n\n\n==========================================")
                print("Do you want to perform another operation?")
                print("- 1 = Si")
                print("- 0 = No")
                option = input(": ")
                if option == "":
                    print("Select one option")
                elif int(option) not in (0, 1):
                    print("Not valid option")
                elif int(option) == 1:
                    i = True
                    j = False
                else:
                    i = False
                    j = False


def calculator(num1, num2, option_user):
    """
    Perform the selected arithmetic operation.

    Args:
        num1 (int | float): First number entered by the user.
        num2 (int | float): Second number entered by the user.
        option_user (int): Selected operation option.

    Returns:
        int | float | str: Result of the operation or an error message.
    """
    if option_user == 1:
        return num1 + num2
    if option_user == 2:
        return num1 - num2
    if option_user == 3:
        return num1 * num2
    if option_user == 4:
        return num1 / num2
    return "Invalid Option"


def convert_number(num):
    """
    Convert a float to integer if the decimal part is zero.

    Args:
        num (int | float): Number to evaluate.

    Returns:
        int | float: Converted number.
    """
    if isinstance(num, float) and num.is_integer():
        return int(num)
    return num


def validate_option(option):
    """
    Check if the selected option is valid.

    Args:
        option (int): Option chosen by the user.

    Returns:
        bool: True if the option is valid, otherwise False.
    """
    if option not in (1, 2, 3, 4):
        return False
    return True


if __name__ == "__main__":
    main()
