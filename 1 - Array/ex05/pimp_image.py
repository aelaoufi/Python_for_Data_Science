from functools import wraps
import matplotlib.pyplot as plt
import numpy as np


def image_filter(function):
    """Check the image, apply the filter to a copy and display it."""
    @wraps(function)
    def wrapper(array):
        try:
            if (not isinstance(array, np.ndarray) or array.ndim != 3
                    or array.shape[2] != 3):
                raise TypeError("argument must be an RGB image array")
            result = function(array.copy())
            plt.imshow(result)
            plt.title(function.__name__)
            plt.show()
            return result
        except Exception as error:
            print(f"{type(error).__name__}: {error}")
            return None
    return wrapper


@image_filter
def ft_invert(array) -> np.ndarray:
    """Inverts the color of the image received."""
    return 255 - array


@image_filter
def ft_red(array) -> np.ndarray:
    """Keeps only the red channel of the image received."""
    array[:, :, 1:] = 0
    return array


@image_filter
def ft_green(array) -> np.ndarray:
    """Keeps only the green channel of the image received."""
    array[:, :, 0] = 0
    array[:, :, 2] = 0
    return array


@image_filter
def ft_blue(array) -> np.ndarray:
    """Keeps only the blue channel of the image received."""
    array[:, :, :2] = 0
    return array


@image_filter
def ft_grey(array) -> np.ndarray:
    """Turns the image received into shades of grey."""
    array[:] = array.sum(axis=2, keepdims=True) / 3
    return array
