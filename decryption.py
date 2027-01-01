import numpy as np


def decrypt_pixels(encrypted_image, inverse_key):
    """Decrypt image pixels using the modular inverse matrix."""

    height, width, channels = encrypted_image.shape
    decrypted_image = np.zeros_like(encrypted_image)

    for channel in range(channels):

        pixels = encrypted_image[:, :, channel].flatten().astype(int)

        decrypted_pixels = pixels.copy()

        even_length = len(pixels) - (len(pixels) % 2)

        if even_length > 0:
            pixel_pairs = pixels[:even_length].reshape(-1, 2)

            original_pairs = np.dot(
                pixel_pairs, inverse_key.T
            ) % 256

            decrypted_pixels[:even_length] = original_pairs.flatten()

        decrypted_image[:, :, channel] = (
            decrypted_pixels.reshape(height, width)
        )

    return decrypted_image