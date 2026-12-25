import matplotlib.pyplot as plt
import numpy as np
from load_image import ft_load


def ft_transpose(array: np.ndarray) -> np.ndarray:
    """Return a 2D array with its rows and columns swapped."""
    height, width = array.shape
    return np.array([[array[y, x] for y in range(height)]
                     for x in range(width)])


def main():
    """Cut a square from animal.jpeg, transpose it and display it."""
    image = ft_load("animal.jpeg")
    if image is None:
        return
    try:
        square = image[100:500, 450:850, 0:1]
        if square.shape != (400, 400, 1):
            raise ValueError("image is too small to cut")
        print(f"The shape of image is: {square.shape}")
        print(square)
        rotated = ft_transpose(square[:, :, 0])
        print(f"New shape after Transpose: {rotated.shape}")
        print(rotated)
        plt.imshow(rotated, cmap="gray")
        plt.show()
    except Exception as error:
        print(f"{type(error).__name__}: {error}")


if __name__ == "__main__":
    main()
