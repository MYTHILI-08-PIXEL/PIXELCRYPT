import numpy as np


def encrypt_pixels(image_array, key_matrix):
    """Encrypt image pixels using matrix multiplication modulo 256."""

    height, width, channels = image_array.shape
    encrypted_image = np.zeros_like(image_array)

    for channel in range(channels):
        pixels = image_array[:, :, channel].flatten().astype(int)

        encrypted_pixels = pixels.copy()

        # Encrypt complete pairs of pixels
        even_length = len(pixels) - (len(pixels) % 2)

        if even_length > 0:
            pixel_pairs = pixels[:even_length].reshape(-1, 2)

            encrypted_pairs = np.dot(
                pixel_pairs, key_matrix.T
            ) % 256

            encrypted_pixels[:even_length] = encrypted_pairs.flatten()

        encrypted_image[:, :, channel] = (
            encrypted_pixels.reshape(height, width)
        )

    return encrypted_image