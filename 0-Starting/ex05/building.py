import sys


def get_input() -> str:
    """Read text from standard input until EOF."""
    print("What is the text to count?")
    text = sys.stdin.read()
    return (text)


def count_chars(text: str):
    """Print the total number of characters in the text."""
    print(f"The text contains {len(text)} characters:")


def count_spaces(text: str):
    """Count and print the number of whitespaces."""
    print(f"{sum(1 for char in text if char.isspace())} spaces")


def count_uppers(text: str):
    """Count and print the number of uppercase characters."""
    print(f"{sum(1 for char in text if char.isupper())} upper letters")


def count_lowers(text: str):
    """Count and print the number of lowercase characters."""
    print(f"{sum(1 for char in text if char.islower())} lower letters")


def count_punctuations(text: str):
    """Count and print the number of punctuations."""
    print(
        f"{sum(1 for char in text if char in string.punctuation)} "
        "punctuation marks"
    )


def count_digits(text: str):
    """Count and print the number of digits."""
    print(f"{sum(1 for char in text if (char.isdigit()))} digits")


def print_counts():
    """Call the read function,Handle errors and call all the count functions"""
    try:
        if (len(sys.argv) > 2):
            raise AssertionError("more than one argument is provided")
        elif (len(sys.argv) == 2):
            text = sys.argv[1]
        else:
            text = get_input()
        count_chars(text)
        count_uppers(text)
        count_lowers(text)
        count_punctuations(text)
        count_spaces(text)
        count_digits(text)
    except AssertionError as error:
        print(f"AssertionError: {error}")


def main():
    """Call the function that calls everything else"""
    print_counts()


if __name__ == "__main__":
    main()
