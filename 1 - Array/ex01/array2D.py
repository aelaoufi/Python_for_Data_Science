def slice_me(family: list, start: int, end: int) -> list:
    """Print the shape of a 2D list and return its rows start:end."""
    try:
        if type(family) is not list or not family or any(
                type(row) is not list for row in family):
            raise TypeError("family must be a non-empty 2D list")
        if any(len(row) != len(family[0]) for row in family):
            raise ValueError("all rows must be the same size")
        if type(start) is not int or type(end) is not int:
            raise TypeError("start and end must be int")
    except (TypeError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")
        return []
    sliced = family[start:end]
    print(f"My shape is : ({len(family)}, {len(family[0])})")
    print(f"My new shape is : ({len(sliced)}, {len(family[0])})")
    return sliced
