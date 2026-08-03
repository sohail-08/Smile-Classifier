from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

from app.core.database import SessionLocal
from app.models.history import History

router = APIRouter()

templates = Jinja2Templates(directory="app/templates")


@router.get("/history")
async def history_page(request: Request):

    db = SessionLocal()

    history = (
        db.query(History)
        .order_by(History.created_at.desc())
        .all()
    )

    db.close()

    return templates.TemplateResponse(
        request=request,
        name="history.html",
        context={
            "request": request,
            "history": history,
        },
    )