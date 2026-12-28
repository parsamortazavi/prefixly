from decimal import Decimal, InvalidOperation

prefixes = {
    "d": -1,
    "c": -2,
    "m": -3,
    "µ": -6,
    "n": -9,
    "p": -12,
    "": 0,
    "da": 1,
    "h": 2,
    "k": 3,
    "M": 6,
    "G": 9,
    "T": 12
}

def validate_input(user_input: str, prefix_1: str, prefix_2: str) -> tuple[Decimal, int, int]:
    """Validate the input number and SI prefixes.

    Args:
        user_input: The number to convert.
        prefix_1: The source SI prefix.
        prefix_2: The target SI prefix.

    Returns:
        A tuple containing the Decimal number and both prefix powers.

    Raises:
        InvalidOperation: If the number is invalid.
        TypeError: If the input type is invalid.
        ValueError: If the number is non-finite or a prefix is invalid.
    """

    try:
        number = Decimal(user_input)

    except InvalidOperation:
        raise InvalidOperation("Invalid number.")
    
    except TypeError:
        raise TypeError("Invalid input type.")

    if not number.is_finite():
        raise ValueError("Only finite numbers are allowed.")

    if not isinstance(prefix_1, str):
        raise TypeError("Prefix 1 must be a string.")

    if not isinstance(prefix_2, str):
        raise TypeError("Prefix 2 must be a string.")
    
    if prefix_1 not in prefixes:
        raise ValueError("Invalid prefix 1.")

    if prefix_2 not in prefixes:
        raise ValueError("Invalid prefix 2.")

    return number, prefixes[prefix_1], prefixes[prefix_2]

    
def convert(user_input: str, prefix_1: str, prefix_2: str) -> Decimal:
    """Convert a number between two SI prefixes.

    Args:
        user_input: The number to convert.
        prefix_1: The source SI prefix.
        prefix_2: The target SI prefix.

    Returns:
        The converted number as a Decimal.
    """

    number, prefix_1, prefix_2 = validate_input(user_input, prefix_1, prefix_2)

    result = number * Decimal(10) ** (prefix_1 - prefix_2)

    return result


def format_result(user_input: str, prefix_1: str, prefix_2: str) -> str:
    """Format the converted number as a string.

    Args:
        user_input: The number to convert.
        prefix_1: The source SI prefix.
        prefix_2: The target SI prefix.

    Returns:
        The formatted conversion result as a string.
    """

    result = convert(user_input, prefix_1, prefix_2)

    return format(result, 'f')

if __name__ == "__main__":
    user_input = input("Enter a number: ")
    prefix_1 = input("Enter the source prefix: ")
    prefix_2 = input("Enter the target prefix: ")
    print(f"\nConverted result: {format_result(user_input, prefix_1, prefix_2)}")