import numpy as np
from PIL import Image


def ft_load(path: str) -> np.ndarray:
    """Load an image, print its shape, return its RGB pixels (or None)."""
    try:
        with Image.open(path) as image:
            array = np.array(image.convert("RGB"))
    except Exception as error:
        print(f"{type(error).__name__}: {error}")
        return None
    print(f"The shape of image is: {array.shape}")
    return array
