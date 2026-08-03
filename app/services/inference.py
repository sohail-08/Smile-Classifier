import uuid
from pathlib import Path

from fastapi import UploadFile
from PIL import Image

from app.core.database import SessionLocal
from app.models.history import History
from ml.inference import SmileClassifier


UPLOAD_DIR = Path("uploads/classified")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


class InferenceService:

    @staticmethod
    async def classify(upload_file: UploadFile):

        try:

            filename = f"{uuid.uuid4()}.jpg"

            save_path = UPLOAD_DIR / filename

            image = Image.open(upload_file.file)

            image = image.convert("RGB")

            image.save(
                save_path,
                "JPEG",
                quality=95,
            )

            upload_file.file.close()

            classifier = SmileClassifier()

            prediction = classifier.predict(
                str(save_path)
            )

            db = SessionLocal()

            history = History(
                image_path=f"uploads/classified/{filename}",
                predicted_class=prediction,
            )

            db.add(history)

            db.commit()

            db.refresh(history)

            db.close()

            return {
                "success": True,
                "prediction": prediction,
                "image_path": f"/uploads/classified/{filename}",
            }

        except Exception as e:

            return {
                "success": False,
                "message": str(e),
            }