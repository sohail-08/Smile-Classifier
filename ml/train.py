from pathlib import Path

import joblib

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
)

from sklearn.model_selection import train_test_split
from sklearn.svm import LinearSVC

from ml.dataset_loader import load_dataset


MODEL_PATH = Path("trained_model")
MODEL_FILE = MODEL_PATH / "smile_classifier.pkl"


def train_model(dataset_path):
    """
    Train the smile classifier and save the model.
    """

    print("=" * 50)
    print("Loading Dataset...")
    print("=" * 50)

    X, y = load_dataset(dataset_path)

    if len(X) == 0:
        raise Exception("No images found for training.")

    print(f"\nTotal Images : {len(y)}")
    print(f"Feature Size : {X.shape[1]}")

    print("\nSplitting Dataset...")

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y,
    )

    print(f"Training Images : {len(y_train)}")
    print(f"Testing Images  : {len(y_test)}")

    print("\nTraining Linear SVM...")

    model = LinearSVC(
        random_state=42,
        max_iter=10000,
    )

    model.fit(X_train, y_train)

    print("\nEvaluating Model...")

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    report = classification_report(
        y_test,
        predictions,
    )

    matrix = confusion_matrix(
        y_test,
        predictions,
    )

    print(f"\nAccuracy : {accuracy:.4f}")
    print("\nClassification Report\n")
    print(report)

    print("Confusion Matrix\n")
    print(matrix)

    MODEL_PATH.mkdir(exist_ok=True)

    joblib.dump(model, MODEL_FILE)

    print("\nModel Saved Successfully!")
    print(MODEL_FILE)

    return {
        "accuracy": round(float(accuracy), 4),
        "total_images": len(y),
        "smile_images": int((y == 1).sum()),
        "non_smile_images": int((y == 0).sum()),
        "train_images": len(y_train),
        "test_images": len(y_test),
        "classification_report": report,
        "confusion_matrix": matrix.tolist(),
    }


if __name__ == "__main__":
    train_model("dataset")