from give_bmi import give_bmi, apply_limit


def main():
    """Test the subject example, then the error cases."""
    height = [2.71, 1.15]
    weight = [165.3, 38.4]
    bmi = give_bmi(height, weight)
    print(bmi, type(bmi))
    print(apply_limit(bmi, 26))

    print(give_bmi([1.80], [70, 80]))
    print(give_bmi(["1.80"], [70]))
    print(give_bmi([0], [70]))
    print(give_bmi(None, [70]))
    print(apply_limit(bmi, "26"))


if __name__ == "__main__":
    main()
