from load_image import ft_load


def main():
    """Test the subject example, then the error cases."""
    print(ft_load("landscape.jpg"))

    print(ft_load("missing.jpg"))
    print(ft_load("tester.py"))
    print(ft_load(None))


if __name__ == "__main__":
    main()
