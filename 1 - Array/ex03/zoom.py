import matplotlib.pyplot as plt
from load_image import ft_load


def main():
    """Load animal.jpeg, print its data and display a zoom of it."""
    image = ft_load("animal.jpeg")
    if image is None:
        return
    print(image)
    try:
        zoom = image[100:500, 450:850, 0:1]
        if zoom.shape != (400, 400, 1):
            raise ValueError("image is too small to zoom")
        print(f"New shape after slicing: {zoom.shape}")
        print(zoom)
        plt.imshow(zoom, cmap="gray")
        plt.show()
    except Exception as error:
        print(f"{type(error).__name__}: {error}")


if __name__ == "__main__":
    main()
