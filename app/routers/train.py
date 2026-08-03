import json
from pathlib import Path

from fastapi import APIRouter, File, Request, UploadFile
from fastapi.templating import Jinja2Templates

from app.services.training import TrainingService

router = APIRouter()

templates = Jinja2Templates(directory="app/templates")


def get_training_info():
    """
    Read last training information from JSON file.
    """

    info_file = Path("data/training_info.json")

    if not info_file.exists():
        return None

    try:
        with open(info_file, "r") as file:
            data = json.load(file)

        if data:
            return data

    except Exception:
        pass

    return None


@router.get("/train")
async def train_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="train.html",
        context={
            "request": request,
            "training_info": get_training_info(),
        },
    )


@router.post("/train")
async def train_model_route(
    request: Request,
    smile_images: list[UploadFile] = File(...),
    non_smile_images: list[UploadFile] = File(...),
):

    response = await TrainingService.train(
        smile_images,
        non_smile_images,
    )

    if response["success"]:

        return templates.TemplateResponse(
            request=request,
            name="result.html",
            context={
                "request": request,
                "message": response["message"],
                "result": response["result"],
            },
        )

    return templates.TemplateResponse(
        request=request,
        name="train.html",
        context={
            "request": request,
            "error": response["message"],
            "training_info": get_training_info(),
        },
    )