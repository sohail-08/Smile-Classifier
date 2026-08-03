import json
import shutil
import uuid
from datetime import datetime
from pathlib import Path

from fastapi import UploadFile
from PIL import Image

from ml.train import train_model


DATASET_DIR = Path("dataset")

SMILE_DIR = DATASET_DIR / "smile"
NON_SMILE_DIR = DATASET_DIR / "non_smile"


class TrainingService:

    @staticmethod
    def clear_dataset():
        """
        Delete previous uploaded images.
        """
        if SMILE_DIR.exists():
            shutil.rmtree(SMILE_DIR)

        if NON_SMILE_DIR.exists():
            shutil.rmtree(NON_SMILE_DIR)

        SMILE_DIR.mkdir(parents=True, exist_ok=True)
        NON_SMILE_DIR.mkdir(parents=True, exist_ok=True)

    @staticmethod
    async def save_images(files, folder):

        for file in files:

            filename = f"{uuid.uuid4()}.jpg"

            save_path = folder / filename

            image = Image.open(file.file)
            image = image.convert("RGB")

            image.save(
                save_path,
                "JPEG",
                quality=95,
            )

            file.file.close()

    @staticmethod
    def delete_uploaded_images():

        if SMILE_DIR.exists():
            shutil.rmtree(SMILE_DIR)

        if NON_SMILE_DIR.exists():
            shutil.rmtree(NON_SMILE_DIR)

    @staticmethod
    async def train(
        smile_images,
        non_smile_images,
    ):

        try:

            # Remove previous uploaded images
            TrainingService.clear_dataset()

            # Save uploaded smile images
            await TrainingService.save_images(
                smile_images,
                SMILE_DIR,
            )

            # Save uploaded non-smile images
            await TrainingService.save_images(
                non_smile_images,
                NON_SMILE_DIR,
            )

            # Train model
            result = train_model("dataset")

            # Save training information
            training_info = {
                "last_training": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"),
                "accuracy": result["accuracy"],
                "total_images": result["total_images"],
                "smile_images": result["smile_images"],
                "non_smile_images": result["non_smile_images"],
                "train_images": result["train_images"],
                "test_images": result["test_images"],
            }

            with open("data/training_info.json", "w") as f:
                json.dump(training_info, f, indent=4)

            return {
                "success": True,
                "message": "Model trained successfully.",
                "result": result,
            }

        except Exception as e:

            return {
                "success": False,
                "message": str(e),
            }

        finally:

            # Delete uploaded images
            TrainingService.delete_uploaded_images()