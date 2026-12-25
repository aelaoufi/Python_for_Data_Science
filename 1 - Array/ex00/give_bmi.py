def check_numbers(*lists) -> None:
    """Raise a TypeError if any argument is not a list of int or float."""
    for lst in lists:
        if type(lst) is not list or any(type(x) not in (int, float)
                                        for x in lst):
            raise TypeError("arguments must be lists of int or float")


def give_bmi(height: list[int | float],
             weight: list[int | float]) -> list[int | float]:
    """Return the BMI (weight / height²) of each person, [] on error."""
    try:
        check_numbers(height, weight)
        if len(height) != len(weight):
            raise ValueError("lists must be the same size")
        if any(x <= 0 for x in height + weight):
            raise ValueError("heights and weights must be positive")
        return [w / h ** 2 for h, w in zip(height, weight)]
    except (TypeError, ValueError, ArithmeticError) as error:
        print(f"{type(error).__name__}: {error}")
        return []


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """Return True for each BMI above the limit, [] on error."""
    try:
        check_numbers(bmi)
        if type(limit) is not int:
            raise TypeError("limit must be an int")
        return [x > limit for x in bmi]
    except TypeError as error:
        print(f"TypeError: {error}")
        return []
