from pathlib import Path

import cv2
import numpy as np
from PIL import Image


def convert_to_jpg(image_path: str) -> str:
    """
    Convert any image format to JPG.

    Returns the path of the JPG image.
    """

    image_path = Path(image_path)

    if image_path.suffix.lower() == ".jpg":
        return str(image_path)

    image = Image.open(image_path).convert("RGB")

    jpg_path = image_path.with_suffix(".jpg")

    image.save(jpg_path, "JPEG")

    return str(jpg_path)


def read_image(image_path: str) -> np.ndarray:
    """
    Read image using OpenCV.
    """

    image = cv2.imread(image_path)

    if image is None:
        raise ValueError(f"Cannot read image: {image_path}")

    return image


def resize_image(image: np.ndarray, size=(128, 128)) -> np.ndarray:
    """
    Resize image.
    """

    return cv2.resize(image, size)


def convert_to_gray(image: np.ndarray) -> np.ndarray:
    """
    Convert BGR image to grayscale.
    """

    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)


def preprocess_image(image_path: str) -> np.ndarray:
    """
    Complete preprocessing pipeline.
    """

    image_path = convert_to_jpg(image_path)

    image = read_image(image_path)

    image = resize_image(image)

    image = convert_to_gray(image)

    return image