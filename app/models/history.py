from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from zoneinfo import ZoneInfo

from app.core.database import Base


class History(Base):
    __tablename__ = "history"

    id = Column(Integer, primary_key=True, index=True)

    image_path = Column(String, nullable=False)

    predicted_class = Column(String, nullable=False)

    created_at = Column(
        DateTime,
        default=lambda: datetime.now(ZoneInfo("Asia/Dhaka"))
    )