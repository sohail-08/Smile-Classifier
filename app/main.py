from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.core.database import Base, engine
from app.routers import home, train, classify, history
from fastapi.staticfiles import StaticFiles
import app.models.history  # noqa: F401

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Smile Classifier - 30232",
    version="1.0.0"
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.mount(
    "/uploads",
    StaticFiles(directory="uploads"),
    name="uploads",
)

app.include_router(home.router)
app.include_router(train.router)
app.include_router(classify.router)
app.include_router(history.router)