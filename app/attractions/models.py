from sqlalchemy import Column, Integer, String, Float, Text
from sqlalchemy.types import JSON

from app.database import Base


class Attraction(Base):
    __tablename__ = "attractions"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), unique=True, nullable=False, index=True)
    description = Column(Text, nullable=True)
    secondary_info = Column(String(255), nullable=True)
    bubble_rating_count = Column(Integer, nullable=True)
    bubble_rating = Column(Float, nullable=True)
    card_photos = Column(JSON, nullable=True)
    travel_times = Column(JSON, nullable=True)
