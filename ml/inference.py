from pathlib import Path

import joblib
import numpy as np

from ml.preprocessing import preprocess_image
from ml.feature_extractor import extract_hog_features


MODEL_PATH = Path("trained_model/smile_classifier.pkl")


class SmileClassifier:

    def __init__(self):

        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                "Model file not found. Please train the model first."
            )

        self.model = joblib.load(MODEL_PATH)

    def predict(self, image_path: str):

        image = preprocess_image(image_path)

        features = extract_hog_features(image)

        features = np.array(features).reshape(1, -1)

        prediction = self.model.predict(features)[0]

        if prediction == 1:
            label = "Smile"
        else:
            label = "Non Smile"

        return label