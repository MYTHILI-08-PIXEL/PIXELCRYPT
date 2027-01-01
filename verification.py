import numpy as np


def verify_decryption(original_image, decrypted_image):
    """Check whether the decrypted image matches the original."""

    is_identical = np.array_equal(
        original_image,
        decrypted_image
    )

    total_pixels = original_image.size
    matching_pixels = np.sum(
        original_image == decrypted_image
    )

    accuracy = (matching_pixels / total_pixels) * 100

    return {
        "success": is_identical,
        "matching_pixels": int(matching_pixels),
        "total_pixels": int(total_pixels),
        "accuracy": round(accuracy, 2)
    }