import sys
from ft_filter import ft_filter


def split_string(text) -> list[str]:
    """splits the first argument"""
    splitted = text.split(" ")
    return (splitted)


def filter_string(text, num):
    """filters the splitted argument"""
    splitted = split_string(text)
    filtered = ft_filter(lambda item: len(item) > num, splitted)
    print(filtered)


def main():
    """handle args errors"""
    try:
        if len(sys.argv) != 3:
            raise AssertionError("the arguments are bad")
        text = sys.argv[1]
        try:
            num = int(sys.argv[2])
        except ValueError:
            raise AssertionError("the arguments are bad")
        filter_string(text, num)
    except AssertionError as error:
        print(f"AssertionError: {error}")


if __name__ == "__main__":
    main()
