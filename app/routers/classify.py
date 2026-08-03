from fastapi import (
    APIRouter,
    Request,
    UploadFile,
    File,
)
from fastapi.templating import Jinja2Templates

from app.services.inference import InferenceService

router = APIRouter()

templates = Jinja2Templates(directory="app/templates")


@router.get("/classify")
async def classify_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="classify.html",
        context={
            "request": request,
        },
    )


@router.post("/classify")
async def classify_image(
    request: Request,
    image: UploadFile = File(...),
):

    response = await InferenceService.classify(image)

    if response["success"]:

        return templates.TemplateResponse(
            request=request,
            name="classify_result.html",
            context={
                "request": request,
                "prediction": response["prediction"],
                "image_path": response["image_path"],
            },
        )

    return templates.TemplateResponse(
        request=request,
        name="classify.html",
        context={
            "request": request,
            "error": response["message"],
        },
    )