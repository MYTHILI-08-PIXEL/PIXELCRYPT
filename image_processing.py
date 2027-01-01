from PIL import Image
import numpy as np


def load_image(uploaded_file):
    """Load an uploaded image and convert it to RGB format."""

    image = Image.open(uploaded_file).convert("RGB")
    image_array = np.array(image)

    return image, image_array


def convert_to_image(image_array):
    """Convert a NumPy array back into an image."""

    return Image.fromarray(
        image_array.astype(np.uint8)
    )


def get_image_dimensions(image_array):
    """Return image height, width and channels."""

    height, width, channels = image_array.shape

    return height, width, channels


def get_pixel_matrix(image_array, channel=0):
    """Extract pixel values from a selected color channel."""

    return image_array[:, :, channel]