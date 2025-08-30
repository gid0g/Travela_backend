from typing import List, Optional

from pydantic import BaseModel, Field, HttpUrl


class TravelTimes(BaseModel):
    duration: str
    walkTime: str
    driveTime: str
    alternateTime: str


class AttractionBase(BaseModel):
    title: str = Field(..., min_length=1)
    description: Optional[str] = None
    secondaryInfo: Optional[str] = None
    bubbleRating_count: Optional[int] = Field(
        default=None, alias="bubbleRating_count")
    bubbleRating_rating: Optional[float] = Field(
        default=None, alias="bubbleRating_rating")
    cardPhotos: List[HttpUrl] = []
    travelTimes: Optional[TravelTimes] = None


class AttractionCreate(AttractionBase):
    pass


class AttractionUpdate(BaseModel):
    description: Optional[str] = None
    secondaryInfo: Optional[str] = None
    bubbleRating_count: Optional[int] = None
    bubbleRating_rating: Optional[float] = None
    cardPhotos: Optional[List[HttpUrl]] = None
    travelTimes: Optional[TravelTimes] = None


class AttractionOut(AttractionBase):
    class Config:
        populate_by_name = True
        from_attributes = True


class BulkDeleteRequest(BaseModel):
    titles: List[str]


class PaginatedAttractions(BaseModel):
    items: List[AttractionOut]
    page: int
    page_size: int
    total: int
    total_pages: int
