from skimage.feature import hog
import numpy as np


def extract_hog_features(image: np.ndarray) -> np.ndarray:
    """
    Extract HOG features from a preprocessed grayscale image.

    Parameters
    ----------
    image : np.ndarray
        Grayscale image (128x128)

    Returns
    -------
    np.ndarray
        1D feature vector
    """

    features = hog(
        image,
        orientations=9,
        pixels_per_cell=(8, 8),
        cells_per_block=(2, 2),
        block_norm="L2-Hys",
        visualize=False,
        feature_vector=True,
    )

    return features