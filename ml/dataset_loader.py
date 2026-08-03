from pathlib import Path
import numpy as np

from ml.preprocessing import preprocess_image
from ml.feature_extractor import extract_hog_features


CLASS_MAPPING = {
    "non_smile": 0,
    "smile": 1,
}


def load_dataset(dataset_path):
    """
    Load dataset from any folder.

    Example

    dataset/
        smile/
        non_smile/
    """

    dataset_dir = Path(dataset_path)

    X = []
    y = []

    for class_name, label in CLASS_MAPPING.items():

        class_dir = dataset_dir / class_name

        if not class_dir.exists():
            continue

        image_files = list(class_dir.glob("*"))

        print(f"Loading {len(image_files)} images from '{class_name}'...")

        for image_path in image_files:

            try:

                image = preprocess_image(str(image_path))

                features = extract_hog_features(image)

                X.append(features)

                y.append(label)

            except Exception as e:

                print(f"Skipping {image_path.name}: {e}")

    return np.array(X), np.array(y)