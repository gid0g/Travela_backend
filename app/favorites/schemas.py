from typing import List, Optional
from pydantic import BaseModel


class TravelTimes(BaseModel):
    duration: str
    walkTime: str
    driveTime: str
    alternateTime: str


class BubbleRating(BaseModel):
    rating: float
    count: str


class ExtractedHotel(BaseModel):
    id: str
    title: str
    cardPhotos: List[str]
    primaryInfo: Optional[str] = None
    secondaryInfo: str
    bubbleRating: BubbleRating
    travelTimes: TravelTimes


class FavoriteCreate(BaseModel):
    hotel: ExtractedHotel


class FavoriteOut(FavoriteCreate):
    id: int

    class Config:
        from_attributes = True



